#!/usr/bin/env bash
# Checks every Gemara file in this repo against the Gemara v1.6.0 schemas.
set -euo pipefail
GEMARA=github.com/gemaraproj/gemara@v1.6.0
fail=0
check() {
  if cue vet -c -d "#$1" "$GEMARA" "$2"; then echo "ok    $2 ($1)"; else echo "FAIL  $2 ($1)"; fail=1; fi
}
check GuidanceCatalog   gemara-guidance.yaml
check CapabilityCatalog gemara-capabilities.yaml
check ThreatCatalog     gemara-threats.yaml
check ControlCatalog    gemara-controls.yaml
check Policy            gemara-policy.yaml
check EvaluationLog     gemara-eval-pr723.yaml
check EvaluationLog     gemara-eval-website-pr91.yaml
check EvaluationLog     gemara-eval-v1.6.0-errors.yaml
check EvaluationLog     gemara-eval-auto.yaml
check AuditLog          gemara-audit.yaml
exit $fail
