---
type: Card
card_version: 0.1
title: leave-no-trace
target_version: 0.0.0
description: Make coding-agent sessions clean up after themselves and sweep what finished sessions left behind (stale git worktrees, nested checkouts, scratch folders, temp and compiler files, orphaned processes)...
timestamp: "2026-12-14T02:04:07Z"
target_digest: "sha256:321e95d82c765705466d02d05830d9e1754ee29eaee5f7d1d357a2c3aa74e072"
bom:
  files: 4
  algorithm: sha256-manifest
identity: "did:web:saschb2b.com"
signing: null
transparency: null
capability:
  model: executable
  manifest_declared: permissions.yaml
  source: declared
  network: see-manifest
  shell: null
  filesystem_writes: null
  network_evidence: []
  shell_evidence:
    - scripts/sweep.py
    - scripts/test_sweep.py
  declared_external_sources: []
risk_tier: executable-L1
content_provenance:
  applicable: false
attestations: []
expires: 2027-12-14
supersedes: null
---

# leave-no-trace

Trust card for `leave-no-trace` (skill). Evidence is graded by the consumer, not asserted here. Run `card.py verify` against the live bundle to evaluate it.

<!--card-data {"type":"Card","card_version":"0.1","title":"leave-no-trace","target_version":"0.0.0","description":"Make coding-agent sessions clean up after themselves and sweep what finished sessions left behind (stale git worktrees, nested checkouts, scratch folders, temp and compiler files, orphaned processes)...","timestamp":"2026-12-14T02:04:07Z","target_digest":"sha256:321e95d82c765705466d02d05830d9e1754ee29eaee5f7d1d357a2c3aa74e072","bom":{"files":4,"algorithm":"sha256-manifest"},"identity":"did:web:saschb2b.com","signing":null,"transparency":null,"capability":{"model":"executable","manifest_declared":"permissions.yaml","source":"declared","network":"see-manifest","shell":null,"filesystem_writes":null,"network_evidence":[],"shell_evidence":["scripts/sweep.py","scripts/test_sweep.py"],"declared_external_sources":[]},"risk_tier":"executable-L1","content_provenance":{"applicable":false},"attestations":[],"expires":"2027-12-14","supersedes":null,"_body":"# leave-no-trace\n\nTrust card for `leave-no-trace` (skill). Evidence is graded by the consumer, not asserted here. Run `card.py verify` against the live bundle to evaluate it."} -->
