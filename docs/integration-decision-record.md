# Integration decision record — C14/C15/C18 delta

Note: this file did not exist in the baseline pack (baseline commit
`7ff7cf218abdea234214d6f8faeaad17e90d504c`); it is created by this delta. Same for
`docs/claim-evidence-index.md`.

## Decisions

- **D1 (C14):** record fee burn as MEASURED (source-level PASS), not
  harness-verified. Rationale: the destruction chain is fully traced
  in pinned source (Transactor.cpp:445, 1420; ApplyContext.h:131;
  Ledger.h:235) and asserted by a runnable check; no live node was
  run, so the claim is scoped to the pinned source.
- **D2 (C15):** record treasury as MEASURED-ABSENT rather than
  UNMEASURED or PASS. Rationale: exhaustive term search over
  `src/`, `include/`, `docs/` returns 0 hits; absence of a control
  is a finding, not a pass. Any future treasury integration must be
  audited as a new governance surface before reliance.
- **D3 (C18):** record amendment rollback as MEASURED-ABSENT.
  Rationale: one-way switch in code (AmendmentTable.cpp:297-302) and
  no disable path in production source. Integration consequence:
  emergency response must rely on pre-activation brakes (veto,
  majority hold) and fix-forward amendments or binary rollout with
  amendment-blocked enforcement; do not plan on rollback of an
  enabled amendment.
- **D4 (scope):** binary/image rollback (docs/RELEASE.md:79-87) and
  pre-activation `Supported::no` pullback
  (docs/upstream-merge-3.1.2-analysis.md:35) are explicitly not
  counted as amendment rollback. Conflating them would overstate
  the control.
- **D5 (evidence form):** each disposition ships a deterministic
  script + unedited log + SHA-256 manifest; scripts emit UNTESTABLE
  (exit 2) when the pinned source is absent instead of passing.
  Pinned-source file hashes are bundled in
  `outputs/pinned-source-excerpts.json` for verification without
  the full tree.

## Assumptions

- Pinned postfiatd commit `0085a1ff885d6a446369cf73a4430f75af22be55` is the assessed source; deployed
  binaries from other commits are out of scope.
- Whitepaper absence claims are carried from the baseline fetch
  (2026-11-25), not re-fetched in this delta.
