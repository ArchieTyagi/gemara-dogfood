# gemara-dogfood

This repo is my try at describing Gemara using Gemara itself.
I started from problems I hit as a new user and a new contributor.
I found Gemara through Privateer.

## Files

- gemara-capabilities.yaml: 3 things Gemara gives a new user and a new contributor
- gemara-threats.yaml: 4 things that can go wrong
- gemara-controls.yaml: 4 checks (CI and review) that stop all 4 problems
- gemara-eval-pr723.yaml: the report card for gemaraproj/gemara PR #723 (passed)
- gemara-eval-website-pr91.yaml: the report card for gemaraproj/website PR #91 (passed)
- gemara-eval-v1.6.0-errors.yaml: the report card for Gemara v1.6.0 error messages (failed, a real gap)
- gemara-policy.yaml: a proposed policy that adopts my 4 controls for schema and docs PRs, and says how each check is run (CI or a reviewer)
- gemara-audit.yaml: my review of the 3 report cards against that policy: 2 strengths, 1 gap (the error message), and 1 control with no report card yet
- check.sh and .github/workflows/check.yml: CI that runs cue vet on all 8 files against v1.6.0 on every push

## How to check them

The outputs/ folder has the real output from my Mac: cue vet on the first six files (outputs/cue-vet-all.txt), and the backwards error behind the failing log (outputs/ctl04-backwards-error.txt), with tool versions.

Run ./check.sh to check all 8 files (it needs cue), or check one file at a time, for example:

    cue vet -c -d '#ThreatCatalog' github.com/gemaraproj/gemara@v1.6.0 gemara-threats.yaml

## What's missing

- There is no guidance catalog yet.
- The evaluation logs were made by hand. CI only checks that the files are valid, it doesn't write the evaluation logs yet. That's the next step.
- The policy is my proposal. It isn't something the Gemara maintainers have agreed to.
