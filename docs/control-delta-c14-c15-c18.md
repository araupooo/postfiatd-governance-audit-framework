# Control delta — C14 fee burn, C15 treasury, C18 amendment rollback

Baseline audit commit: `7ff7cf218abdea234214d6f8faeaad17e90d504c`. Pinned postfiatd commit:
`0085a1ff885d6a446369cf73a4430f75af22be55` (repository `postfiatorg/postfiatd`). Every line number below
was read with `grep -n` on a local checkout of the pinned commit.
Method: deterministic source checks (`scripts/check_c14_fee_burn.py`,
`scripts/check_c15_treasury.py`, `scripts/check_c18_rollback.py`),
each run twice with byte-identical output. No live node was run;
deployment assumptions and exclusions are stated per control. A
missing source tree yields `UNTESTABLE` (exit 2), never a pass.

## C14 — Fee burn / no validator subsidy: PASS (MEASURED)

Baseline record: UNMEASURED — whitepaper statement only, code path
not traced. Delta disposition: the full destruction chain is traced
and asserted by `scripts/check_c14_fee_burn.py`
(output `outputs/c14-fee-burn.log`, SHA-256 `395c21c8c05358d28592e6547d351f805066f219e3a42b6dedc5f0d9dea8b8a9`):

1. Fee deducted from the payer: `Transactor::payFee()`,
   `src/xrpld/app/tx/detail/Transactor.cpp:445` (deduction at
   lines 458 and 470-471).
2. Applied fee destroyed:
   `src/xrpld/app/tx/detail/Transactor.cpp:1420`
   `ctx_.destroyXRP(fee);` guarded by `!view().open() && fee != 0`
   (line 1419), with the comment at lines 1415-1418 stating the fee
   was already deducted and is accounted for in the ledger header.
3. Forwarding: `src/xrpld/app/tx/detail/ApplyContext.h:129-132`.
4. Accumulation: `dropsDestroyed_ += fee;`
   `src/libxrpl/ledger/ApplyStateTable.cpp:548` (also
   `src/libxrpl/ledger/RawStateTable.cpp:333`).
5. Ledger total decremented: `info_.drops -= fee;`
   `src/xrpld/app/ledger/Ledger.h:233-236`. No account is credited.
6. No validator subsidy path: searches for `validator reward`,
   `block reward` and `coinbase` over `src/` and `include/` return
   0 hits each (see log). `destroyXRP` has 18 hits and
   `dropsDestroyed` 10 hits, all in the destruction chain above.

Excerpt (`Transactor.cpp:1415-1420`):

```
        // Charge whatever fee they specified. The fee has already been
        // deducted from the balance of the account that issued the
        // transaction. We just need to account for it in the ledger
        // header.
        if (!view().open() && fee != beast::zero)
            ctx_.destroyXRP(fee);
```

Assumptions/exclusions: source-level measurement only; no transaction
was submitted to a live node, so runtime behaviour of a deployed
binary built from other commits is out of scope. Open-ledger
(pre-close) fee handling is excluded by the line-1419 guard itself.

## C15 — Treasury control: MEASURED-ABSENT

Baseline record: UNMEASURED — 0 hits for "treasury" in `src/` and in
the whitepaper. Delta disposition: absence re-measured over a wider
scope by `scripts/check_c15_treasury.py`
(output `outputs/c15-treasury.log`, SHA-256 `8185a1dee57013e1b19c9f011b4debd45aa7ecac0ff4430ef6303c35b6e6cfbf`):
`treasury`, `sfTreasury` and `treasuryAccount` each return 0 hits
across `src/`, `include/` and `docs/` at the pinned commit. There is
no treasury account, field, transaction type or spending policy to
exercise; the fee vote (`src/xrpld/app/misc/FeeVoteImpl.cpp`, control
C13) remains the only economic control traced. This is a measured
absence, not a pass: if a treasury is added later it is a new,
unaudited governance surface. Exclusion: off-chain/organisational
treasury arrangements are not in the pinned source and are out of
scope; the whitepaper absence is carried from the baseline fetch,
not re-fetched in this delta.

## C18 — Amendment rollback: MEASURED-ABSENT

Baseline record: UNMEASURED — no rollback path; disabling a passed
amendment requires a new amendment. Delta disposition: absence
measured in production source by `scripts/check_c18_rollback.py`
(output `outputs/c18-rollback.log`, SHA-256 `95e6e5bf0b4cd051b57a92bfaf3279cb9390d52f366fbf2c1ecba71b7426b2e9`):

- One-way switch, stated in code:
  `src/xrpld/app/misc/detail/AmendmentTable.cpp:297-302` —
  "Indicates that the amendment has been enabled. This is a one-way
  switch: once an amendment is enabled it can never be disabled, but
  it can be superseded by a subsequent amendment."
- `enable()` only sets the flag: `s.enabled = true;` at
  `AmendmentTable.cpp:770` (function at lines 762-780). Search for
  `s.enabled = false` in `src/xrpld` and `include/` returns 0 hits;
  `rollback`, `unEnable` and `disableFeature` likewise return 0 hits
  in production source (`disableFeature` exists only in test code
  under `src/test/`, excluded from the production search scope).
- On-ledger: `src/xrpld/app/tx/detail/Change.cpp:358` appends to
  `sfAmendments`; no code path removes an entry. The only
  EnableAmendment flags are `tfGotMajority` and `tfLostMajority`
  (`include/xrpl/protocol/TxFlags.h:127-131`), which act before
  enablement. Veto/un-veto (`AmendmentTable.cpp:736-761`) likewise
  only change the pre-activation vote.

Scope exclusions, stated to avoid overclaiming: (1) binary/image
rollback exists as an operations procedure (`docs/RELEASE.md:79-87`,
run the update workflow with a previous version) — that rolls back a
binary, not an enabled amendment, and a rolled-back binary facing an
enabled unsupported amendment becomes amendment-blocked; (2)
pre-activation pullback by marking an amendment `Supported::no` in
`features.macro` is documented in
`docs/upstream-merge-3.1.2-analysis.md:35` — it prevents enablement,
it does not disable an already-enabled amendment. Neither is an
amendment rollback control.

## Pinned-source excerpt manifest

Full record: `outputs/pinned-source-excerpts.json` (paths, cited
spans, git blob SHA-1, SHA-256, permalinks), so cited files can be
verified without the full source tree.

| File | Cited spans | Git blob SHA-1 | SHA-256 |
|---|---|---|---|
| `src/xrpld/app/tx/detail/Transactor.cpp` | 445-478 payFee deduction; 1415-1420 destroyXRP call | `fb84c40ff2e300e756bee1b4e3d3b995c44d343d` | `f68aed0f1eb6e592100bfcf3a7e5ef4e28c1e77ddc5cdcdc4dc3a7502fd625f4` |
| `src/xrpld/app/tx/detail/ApplyContext.h` | 129-132 destroyXRP forwarding | `0344771a43d579d0551db7dcc648a2846b70773e` | `241631146bf1f4fc5547b5b3833639da773709e463bb56b4db7776d9c2873e31` |
| `src/libxrpl/ledger/ApplyStateTable.cpp` | 546-549 dropsDestroyed accumulation | `0c082a39215071aa0620c57fbec960f32008566c` | `d7b89888f5ea3306e9dc9fc32a7c96360d64aed5e61edf39d4f0201eca4eb3ab` |
| `src/xrpld/app/ledger/Ledger.h` | 233-236 info_.drops -= fee | `552f59ff19c171d8e216b2761cc0a4e8f928f1dd` | `a774ae8608fab05260de0154918f34e65da6cef094f656c58f2fa1202bd89786` |
| `src/xrpld/app/misc/FeeVoteImpl.cpp` | fee-vote control (C13); no treasury counterpart | `85b5791d675a287ff2ceafb6f786768cbeac7889` | `39fb77c498f7e67612544fda4872197fdb0c692260a2304571649064c6970fe8` |
| `src/xrpld/app/misc/detail/AmendmentTable.cpp` | 297-302 one-way switch; 736-780 veto/unVeto/enable | `b13e40c3aed1ec8dbd9ec68a464caa5f512f113f` | `17442288c19bbf1cf0da1a85e596e3add6218757ec91a22f353cd03e2edbaf33` |
| `src/xrpld/app/tx/detail/Change.cpp` | 308-380 got/lost majority and enable; no removal from sfAmendments | `9079934b0434c4a43e3979e0d257b29962d1c132` | `0adcc813ae9cf1d915d77e45b5e2c7e8f780b44a2daea91ef3a06f87706a0150` |
| `include/xrpl/protocol/TxFlags.h` | 127-131 EnableAmendment flags (got/lost majority only) | `9aece5eb2243b5cf6e4184964b21771e85621873` | `71d6184a9804c5deb7a4aa39bbc682e4f23f16d3c7cdeede59ea3ea8d2c74196` |
