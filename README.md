# gemara-dogfood

This repo is my try at describing Gemara using Gemara itself.
I started from problems I hit as a new user and a new contributor.
I found Gemara through Privateer.

## Files

- gemara-capabilities.yaml: 3 things Gemara gives a new user and a new contributor
- gemara-threats.yaml: 4 things that can go wrong
- gemara-controls.yaml: 2 CI checks that stop the schema problems
- gemara-eval-pr723.yaml: the report card for gemaraproj/gemara PR #723

## How to check them

Check each file with cue vet against Gemara v1.6.0, for example:

    cue vet -c -d '#ThreatCatalog' github.com/gemaraproj/gemara@v1.6.0 gemara-threats.yaml

## What's missing

- THR01 and THR02 (the docs problems) have no controls yet. That's what I'd add next.
- There is no guidance catalog or policy yet.
- The evaluation log was made by hand, not by CI.
