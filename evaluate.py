"""Run my Gemara CI controls against a gemara checkout and write an evaluation log.

Usage: python3 evaluate.py <path to a gemaraproj/gemara checkout> [output file]
Needs: go and cue on PATH (the same tools make test needs).

It checks the controls that apply to schema pull requests:
- GEMARA.CTL01.AR01: runs make test
- GEMARA.CTL01.AR02: needs a reviewer, so it is marked Needs Review
- GEMARA.CTL02.AR01: every .oasdiff-allow entry has a comment above it
  (it does not run breaking-check itself, that needs a GitHub token)
- GEMARA.CTL04.AR01: puts a typo in a group id and checks whether the
  error names the typo as the invalid value

CTL03 is for docs pull requests and needs a person to read the guide, so it is left out.
"""
import os
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
CATALOG = "GEMARA.ONBOARDING.CTL"
SCHEMA = "github.com/gemaraproj/gemara@v1.6.0"
ORDER = ["Failed", "Unknown", "Needs Review", "Passed", "Not Applicable", "Not Run"]


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def run(cmd, cwd=None):
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def worst(results):
    return min(results, key=ORDER.index)


def assessment(req, description, result, message, steps, start, confidence=None):
    a = {
        "requirement": {"reference-id": CATALOG, "entry-id": req},
        "description": description,
        "result": result,
        "message": message,
        "applicability": ["schema-pr"],
        "steps": steps,
        "steps-executed": len(steps),
        "start": start,
        "end": now(),
    }
    if confidence:
        a["confidence-level"] = confidence
    return a


def ctl01_ar01(repo):
    start = now()
    code, out = run(["make", "test"], cwd=repo)
    if code == 0:
        return assessment("GEMARA.CTL01.AR01", "make test MUST pass on the pull request.",
                          "Passed", "make test exited 0.", ["make test"], start, "High")
    last = [l for l in out.strip().splitlines() if l.strip()][-1:] or ["no output"]
    return assessment("GEMARA.CTL01.AR01", "make test MUST pass on the pull request.",
                      "Failed", f"make test exited {code}. Last line: {last[0][:200]}", ["make test"], start, "High")


def ctl01_ar02():
    return assessment(
        "GEMARA.CTL01.AR02",
        "Every new or changed constraint MUST have at least one fixture that passes and one that fails, "
        "each listed in test/test-data/fixtures.yaml.",
        "Needs Review",
        "A script can't tell which constraints a pull request changed, so a reviewer has to check the fixtures.",
        ["left for a reviewer"], now())


def ctl02_ar01(repo):
    start = now()
    path = os.path.join(repo, ".oasdiff-allow")
    if not os.path.exists(path):
        return assessment("GEMARA.CTL02.AR01",
                          "make breaking-check MUST pass, or every change it reports MUST have an entry in "
                          ".oasdiff-allow with a comment explaining why it is okay.",
                          "Passed", "There is no .oasdiff-allow file, so there are no unexplained exceptions "
                          "(this step does not run breaking-check itself).",
                          ["look for .oasdiff-allow"], start, "Medium")
    missing, commented = [], False
    for n, line in enumerate(open(path), 1):
        s = line.strip()
        if not s:
            commented = False
        elif s.startswith("#"):
            commented = True
        elif not commented:
            missing.append(n)
    ok = not missing
    msg = ("Every .oasdiff-allow entry has a comment above it" if ok
           else f"Entries with no comment above them on lines {', '.join(map(str, missing))}")
    return assessment("GEMARA.CTL02.AR01",
                      "make breaking-check MUST pass, or every change it reports MUST have an entry in "
                      ".oasdiff-allow with a comment explaining why it is okay.",
                      "Passed" if ok else "Failed",
                      msg + " (this step does not run breaking-check itself).",
                      ["read .oasdiff-allow", "check each block of entries starts with a comment"],
                      start, "Medium")


def ctl04_ar01():
    start = now()
    src = open(os.path.join(HERE, "gemara-controls.yaml")).read()
    typo = src.replace("group: CI\n", "group: CII\n", 1)
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, "typo.yaml")
        open(f, "w").write(typo)
        code, out = run(["cue", "vet", "-c", "-d", "#ControlCatalog", SCHEMA, f], cwd=d)
    first = out.strip().splitlines()[0] if out.strip() else ""
    if code == 0:
        result, msg = "Failed", "cue vet accepted a group id that isn't declared."
    elif re.search(r'invalid value "CII"', first) or ('"CII"' in first and "not" in first and "list.Contains" not in first):
        result, msg = "Passed", f"The error names the typo: {first[:200]}"
    else:
        result, msg = "Failed", f"The error calls the declared groups the invalid value: {first[:200]}"
    return assessment("GEMARA.CTL04.AR01",
                      "When a value must be one of a list of names (like a group id), the error MUST name the "
                      "reader's wrong value as the invalid one, not the list of correct names.",
                      result, msg,
                      ["copy gemara-controls.yaml and change the first group CI to CII",
                       f"cue vet -c -d '#ControlCatalog' {SCHEMA} on the copy",
                       "read the first line of the error"], start, "High")


def control(entry, name, logs):
    r = worst([a["result"] for a in logs])
    return {"name": name, "control": {"reference-id": CATALOG, "entry-id": entry}, "result": r,
            "message": "; ".join(f"{a['requirement']['entry-id']}: {a['result']}" for a in logs),
            "assessment-logs": logs}


def yaml(v, ind=0):
    pad = "  " * ind
    if isinstance(v, dict):
        out = []
        for k, x in v.items():
            if isinstance(x, (dict, list)) and x:
                out.append(f"{pad}{k}:\n{yaml(x, ind + 1)}")
            else:
                out.append(f"{pad}{k}: {scalar(x)}")
        return "\n".join(out)
    out = []
    for x in v:
        if isinstance(x, dict):
            body = yaml(x, ind + 1).splitlines()
            out.append(f"{pad}- {body[0].strip()}")
            out += body[1:]
        else:
            out.append(f"{pad}- {scalar(x)}")
    return "\n".join(out)


def scalar(x):
    if isinstance(x, int):
        return str(x)
    return '"' + str(x).replace("\\", "\\\\").replace('"', '\\"') + '"'


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    repo = os.path.abspath(sys.argv[1])
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "gemara-eval-auto.yaml")
    _, sha = run(["git", "rev-parse", "--short", "HEAD"], cwd=repo)
    sha = sha.strip() or "unknown"

    evals = [
        control("GEMARA.CTL01", "schema changes are tested with fixtures", [ctl01_ar01(repo), ctl01_ar02()]),
        control("GEMARA.CTL02", "breaking changes are caught before release", [ctl02_ar01(repo)]),
        control("GEMARA.CTL04", "errors name your wrong value", [ctl04_ar01()]),
    ]
    log = {
        "metadata": {
            "id": "GEMARA.ONBOARDING.EVAL.AUTO",
            "type": "EvaluationLog",
            "gemara-version": "v1.6.0",
            "version": "0.1.0",
            "description": f"CI controls checked automatically by evaluate.py against gemaraproj/gemara at {sha}",
            "author": {"id": "evaluate-py", "name": "evaluate.py", "type": "Software"},
            "mapping-references": [{"id": CATALOG, "title": "Gemara contributor CI controls", "version": "0.2.0"}],
        },
        "result": worst([e["result"] for e in evals]),
        "target": {"id": f"gemara-{sha}", "name": f"gemaraproj/gemara at {sha}", "type": "Software",
                   "uri": "https://github.com/gemaraproj/gemara"},
        "evaluations": evals,
    }
    open(out, "w").write(yaml(log) + "\n")
    for e in evals:
        for a in e["assessment-logs"]:
            print(f"{a['result']:<13} {a['requirement']['entry-id']}: {a['message'][:110]}")
    print(f"overall: {log['result']}  ->  {out}")


if __name__ == "__main__":
    main()
