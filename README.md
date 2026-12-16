# gemara-dogfood

This repo is my try at describing Gemara using Gemara itself.
I started from problems I hit as a new user and a new contributor.
I found Gemara through Privateer.

## Files

- gemara-guidance.yaml: my draft of Gemara's objectives: 4 guidelines on staying stable (one spec version everywhere, no surprise breaks) and being easy to start (docs and errors)
- gemara-capabilities.yaml: 3 things Gemara gives a new user and a new contributor
- gemara-threats.yaml: 4 things that can go wrong
- gemara-controls.yaml: 4 checks (CI and review) that stop all 4 problems
- gemara-eval-pr723.yaml: the report card for gemaraproj/gemara PR #723 (passed)
- gemara-eval-website-pr91.yaml: the report card for gemaraproj/website PR #91 (passed)
- gemara-eval-v1.6.0-errors.yaml: the report card for Gemara v1.6.0 error messages (failed, a real gap)
- gemara-policy.yaml: a proposed policy that adopts my 4 controls for schema and docs PRs, and says how each check is run (CI or a reviewer)
- evaluate.py: runs my CI controls against a gemara checkout and writes the evaluation log by itself: make test, the .oasdiff-allow comments, and a typo test for the error message. The fixture check is marked Needs Review, because a script can't tell which constraints a PR changed
- gemara-eval-auto.yaml: the evaluation log evaluate.py wrote for gemara main (Failed, because of the backwards error, issue #767)
- gemara-audit.yaml: my review of the report cards against that policy: 2 strengths, 1 gap (the error message, filed as gemaraproj/gemara#767), and 1 control that's only partly checked
- check.sh and .github/workflows/check.yml: CI that runs cue vet on all 10 files against v1.6.0 on every push, and every Monday runs evaluate.py on gemara main and keeps the new evaluation log

## How to check them

The outputs/ folder has the real output from my Mac: cue vet on the first six files (outputs/cue-vet-all.txt), and the backwards error behind the failing log (outputs/ctl04-backwards-error.txt), with tool versions.

Run ./check.sh to check all 10 files (it needs cue), or check one file at a time, for example:

    cue vet -c -d '#ThreatCatalog' github.com/gemaraproj/gemara@v1.6.0 gemara-threats.yaml

## What's missing

- The guidance catalog is my guess at Gemara's objectives from the outside. The real objectives should come from the maintainers.
- Three evaluation logs were made by hand. evaluate.py automates the schema PR checks, but it doesn't run breaking-check (needs a GitHub token) or read docs PRs yet.
- The policy is my proposal. It isn't something the Gemara maintainers have agreed to.
