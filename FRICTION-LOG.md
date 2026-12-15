# Friction log

Things that confused me or slowed me down while using and contributing to Gemara.

- Who: Archi Tyagi (ArchieTyagi)
- When: December 2026
- Setup: macOS 27.2.1, go1.26.5, CUE v0.18.0 (and CUE v0.15.4 for the repo checks, see entry 7)
- Gemara: v1.6.0 and main

## Scenario 1: as a new user, write my first control catalog

I followed the first tutorial, then the control catalog guide. Entries 1 to 5.

ENTRY 1: cue not found after installing
What I did: installed CUE, then typed cue version
What I expected: to see the version
What happened: zsh: command not found: cue
Fix: added Go's bin folder to PATH, then it worked
Status: small, the tutorial already mentions this fix.

ENTRY 2: the error message reads backwards
What I did: changed the group in control 1 to EXAMPLE.WEB.ACESS (on purpose, tutorial step 3)
What I expected: the error to say clearly that ACESS is wrong
What happened: it said invalid value ["EXAMPLE.WEB.ACCESS"], so it called the correct name "invalid", and the real typo was hidden inside list.Contains("EXAMPLE.WEB.ACESS"). There was also no "did you mean ACCESS?" hint.
Status: not reported yet. [gemara#678](https://github.com/gemaraproj/gemara/issues/678) made duplicate-id errors easier to read, but not this group error. The tutorial explains this one.

ENTRY 3: same name in 3 places
What I did: changed the group id instead of the control's group
What I expected: 1 error
What happened: 2 errors instead of the 1 the tutorial showed
Status: not reported, my slip. But the same name appears in 3 places, so it's easy to edit the wrong one.

ENTRY 4: names are case sensitive
What I did: changed the group to ACcESS (small c)
What happened: error, because ACcESS is not ACCESS
Status: not reported, correct behavior. But a newcomer might not know names are case sensitive.

ENTRY 5: "optional" step that isn't really optional
What I did: opened "Write a control catalog" right after the first tutorial
What I expected: to follow it step by step
What happened: it says the threat assessment is optional, but the example already uses a threat catalog (SEC.SLAM.CM.THR), so I didn't know where it came from
Status: I reported it as [website#88](https://github.com/gemaraproj/website/issues/88) and fixed it in [website#91](https://github.com/gemaraproj/website/pull/91).

## Scenario 2: as a new contributor, change a schema and get it reviewed

I compared Privateer output with the tutorial, then made a schema change (gemara PR #723) and ran all the repo checks. Entries 6 to 8.

ENTRY 6: Privateer and the tutorial write gemara-version differently
What I did: ran Privateer and compared its evaluation log with the tutorial
What I expected: the same version format
What happened: Privateer writes v1.5.0, the tutorial uses 1.6.0, and both pass cue vet because the field accepts any text (even "apple")
Status: reported in [gemara#686](https://github.com/gemaraproj/gemara/issues/686). Jen asked me to add a SemVer pattern: [gemara#723](https://github.com/gemaraproj/gemara/pull/723).

ENTRY 7: make cuefmtcheck and make lintcue fail with the newest CUE
What I did: ran make cuefmtcheck and make lintcue with CUE v0.18.0
What I expected: both to pass on an unchanged main
What happened: alias syntax errors in metadata.cue, and "unknown flag: --verbose"
Fix: installed CUE v0.15.4, the version CI and the Go modules use
Status: already reported in [gemara#666](https://github.com/gemaraproj/gemara/issues/666) (assigned), so I didn't open a duplicate.

ENTRY 8: make breaking-check needs the gh tool
What I did: ran make breaking-check for PR #723
What happened: "gh: command not found", and CONTRIBUTING doesn't mention gh
Fix: downloaded openapi.yaml from the v1.6.0 release by hand and ran the breaking-check command directly
Status: not reported, small.

ENTRY 9: the SDK is one schema version behind
What I did: traced why Privateer writes gemara-version v1.5.0
What happened: Privateer uses go-gemara, and go-gemara builds its types from SPECVERSION := v1.5.0 in its Makefile, while the latest Gemara release is v1.6.0 and main is already ahead. Its README also says the types come from gemaraproj/gemara@v0.
Status: not reported. The lag looks known (see go-gemara PR #179), and the README line is small.

## Ranked by severity

- High: entry 6 (wrong data passes the checks silently, fixed in gemara PR #723) and entry 5 (a newcomer can't finish the guide, fixed in website PR #91)
- Medium: entry 2 (the error points the wrong way, but shows the line number; not reported yet) and entry 7 (blocks contributors, has a workaround, tracked in #666)
- Low: entries 3, 4, 8, 9 and 1 (small, or correct behavior that could be explained better)
