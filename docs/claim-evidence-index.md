# Claim–evidence index — C14/C15/C18 delta

Note: this file did not exist in the baseline pack (baseline commit
`7ff7cf218abdea234214d6f8faeaad17e90d504c`); it is created by this delta.

Audit-repository permalinks use the template
`https://github.com/araupooo/postfiatd-governance-audit-framework/blob/<COMMIT>/<path>`
where `<COMMIT>` is the immutable commit that publishes this delta
(replace the placeholder with that commit hash; paths below are
exact). Postfiatd permalinks are pinned to `0085a1ff885d6a446369cf73a4430f75af22be55`.

| Claim | Disposition | Script | Raw output (SHA-256) | Primary source |
|---|---|---|---|---|
| C14 fee is deducted then destroyed; ledger total decremented; no validator reward | PASS / MEASURED | `https://github.com/araupooo/postfiatd-governance-audit-framework/blob/<COMMIT>/scripts/check_c14_fee_burn.py` | `https://github.com/araupooo/postfiatd-governance-audit-framework/blob/<COMMIT>/outputs/c14-fee-burn.log` (`395c21c8c05358d28592e6547d351f805066f219e3a42b6dedc5f0d9dea8b8a9`) | https://github.com/postfiatorg/postfiatd/blob/0085a1ff885d6a446369cf73a4430f75af22be55/src/xrpld/app/tx/detail/Transactor.cpp#L1415-L1420 ; https://github.com/postfiatorg/postfiatd/blob/0085a1ff885d6a446369cf73a4430f75af22be55/src/xrpld/app/ledger/Ledger.h#L233-L236 |
| C15 no treasury mechanism exists at the pinned commit | MEASURED-ABSENT | `https://github.com/araupooo/postfiatd-governance-audit-framework/blob/<COMMIT>/scripts/check_c15_treasury.py` | `https://github.com/araupooo/postfiatd-governance-audit-framework/blob/<COMMIT>/outputs/c15-treasury.log` (`8185a1dee57013e1b19c9f011b4debd45aa7ecac0ff4430ef6303c35b6e6cfbf`) | exhaustive search, 0 hits in `src/`, `include/`, `docs/` (log lists terms/counts) |
| C18 enabled amendment cannot be disabled/rolled back | MEASURED-ABSENT | `https://github.com/araupooo/postfiatd-governance-audit-framework/blob/<COMMIT>/scripts/check_c18_rollback.py` | `https://github.com/araupooo/postfiatd-governance-audit-framework/blob/<COMMIT>/outputs/c18-rollback.log` (`95e6e5bf0b4cd051b57a92bfaf3279cb9390d52f366fbf2c1ecba71b7426b2e9`) | https://github.com/postfiatorg/postfiatd/blob/0085a1ff885d6a446369cf73a4430f75af22be55/src/xrpld/app/misc/detail/AmendmentTable.cpp#L297-L302 ; https://github.com/postfiatorg/postfiatd/blob/0085a1ff885d6a446369cf73a4430f75af22be55/src/xrpld/app/tx/detail/Change.cpp#L356-L380 |
| Cited pinned files are the assessed versions | — | — | `https://github.com/araupooo/postfiatd-governance-audit-framework/blob/<COMMIT>/outputs/pinned-source-excerpts.json` | git blob SHA-1 + SHA-256 per file in that manifest |
| Delta reproduces from a fresh copy | — | scripts above | `https://github.com/araupooo/postfiatd-governance-audit-framework/blob/<COMMIT>/outputs/fresh-clone-delta-reproduction.log` | expected vs actual SHA-256 recorded in the transcript |
| Findings/inventory updated consistently | — | — | `https://github.com/araupooo/postfiatd-governance-audit-framework/blob/<COMMIT>/docs/control-delta-c14-c15-c18.md` | `https://github.com/araupooo/postfiatd-governance-audit-framework/blob/<COMMIT>/docs/control-inventory.md` ; `https://github.com/araupooo/postfiatd-governance-audit-framework/blob/<COMMIT>/docs/findings-report.md` ; `https://github.com/araupooo/postfiatd-governance-audit-framework/blob/<COMMIT>/docs/integration-decision-record.md` |
