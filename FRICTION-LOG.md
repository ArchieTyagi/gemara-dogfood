# Friction log

Things that confused me or slowed me down while using and contributing to Gemara.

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
