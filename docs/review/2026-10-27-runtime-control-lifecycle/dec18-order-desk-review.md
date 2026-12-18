# Order desk and publisher evidence

**Independent Claude Code review requested. No verdict yet.** Run this as one read-only review with two separately reported conclusions in `Vedang1998/Buffalo-Procurement-System`. Check out each exact target in its own disposable directory. Verify both parents, tree identities and manifest digests before reviewing. The branch tip also contains documentation and public evidence. It is not the test target.

## A. Monday order desk

| Reference | Commit | Tree |
| --- | --- | --- |
| Base | `c24fba8c9e9938964391b18eae123e765b9ec9fc` | `e8db1ff03911b92a818b70e98de4fe3024032e6c` |
| First implementation | `467c7f67a5c5a97e4e7b3bd6538d2f2625fe58e5` | `3e495186074a46ad258bce2d4a0bc285a2cb4c06` |
| Review target | `becee204ea0b6a6950ea9f20d841c515339d33ee` | `f2fb5b92221f080724eb738f8e425692e69ec209` |

Use the [source and test manifest](dec18-order-desk-evidence.json), SHA-256 `bfe8f574f3c2e1edb195a35ba42aaf14f283ed2403778098d8f076eb615bc1b8`. Review the 13-file cumulative change and both implementations. The existing [task contract](../../superpowers/plans/2026-10-10-hosted-synthetic-acceptance-plan.md) covers the offline workflow. Preserve the current [external findings](findings.json) and original review scopes.

### Business checks and adversarial cases

1. Trace exact Variant ID, supplier SKU, vendor, frozen pack, sales horizon, trusted incoming and net need from the run through the preview. Check for mixed runs, forged reviewers, injected markup, mutable labels, stale inputs and mismatched decision IDs. Titles must never determine identity.
2. Try altered cases and loose units, including a case-to-loose substitution with unchanged total units, nonfinite input, a valid preview hash reused with edited quantities and a replay. ACCEPT must use the recommendation exactly. Verify EDIT_QUANTITY reprices and requires a reason, with separate MATERIAL confirmation where applicable. Reject and run-only exclusions must stay out of both vendor orders. Try an all-rejected packet.
3. Review fresh UTC clock round-trip on a New York database, true price and stock drift, legacy run immutability, retired V1 controls and the separate diagnostic date used in the local browser audit. Review the non-UTC test limitations in the evidence. A changed database session time zone can still stop replay.
4. Check the server-rendered forms and CSRF gateway transformation, exact approval endpoints, absence of credentials in HTML, retained calculation evidence, blocking workflow stages, GET purity, tamper refusal, download identity after restart and recovery, and no release path. Challenge duplicate lines or altered units, economics and vendor joins in the preview.

### Reconciliation on the final source

| Synthetic scenario | Outcome |
| --- | --- |
| Development V2 | 138 days, 3 mapping batches, 7 decisions, 5 selections, 2 exclusions. Four recommendations yielded two accepts, one edit and one reject. |
| Southern | Variant 1001, 6 cases, 36 units. Merchandise and total $180. |
| Western | Edited 4001 to 2 cases at $42. Accepted 4002 at $18. Merchandise $102 plus one $7 fee gives $109. |
| Recovery | 2 drafts, 3 lines, $282 + $7 = $289. Two CSVs and a 14-member packet each matched across four downloads, including restart and restore on a second cluster. |
| Single vendor | Retire unbuilt V1 with confirmation, prepare V2, approve a material edit to 2 cases at $30, then restart. One $60 draft and a 12-member packet. |
| Phone and desktop | 320, 390 and 1280 CSS pixels. Altered ACCEPT returned 409 before preview and with a valid hash at confirmation. Separate two-location probe preserved frozen stock 2 after a later capture of 17. |

Codex business review found these synthetic totals consistent with the frozen decisions. The Southern book is synthetic and Western uses its synthetic baseline. Forecast confidence is low and availability history limited. The internal CSV has no live Shopify import approval. These runs provide no authority for real prices, inventory or orders.

## B. Narrow November signature-status repair

| Reference | Commit | Tree |
| --- | --- | --- |
| Reviewed base | `216169bfe82a4275ac78fcb54a716d400fe564c8` | `26ac6ec1743769085ea556a2392098bf63496e0c` |
| Repair | `fb2dc86a43330f13376369c59db815dd03eb4d70` | `4fd42f3c33ccd5abcb923239bbee6d2a02ae6373` |

Follow the [narrow recheck](nov3-signature-status-candidate.md) and [original evidence](nov3-status-evidence.json), SHA-256 `e99d124ae4aad300562051489a47ac37597cb4cb2c15b63cbe458b1bf0c8037c`. Review the exact status delta only. Check signer pairing and cardinality, malformed output, negative statuses in either order, benign diagnostics, pre-effect refusal, cleanup and unchanged bounds. Preserve prior findings at their original targets. Do not extend an old verdict to a descendant.

The [December recovery receipt](dec18-public-input-recovery.json), SHA-256 `2b05fd9340e669cda30982037ca87c7a4ae0598d1dd6889db6f1ddbe876e41f0`, supplies supplemental public evidence. The [original updates index](noble-updates-8e3c832a-Packages.xz) has the exact October pin. Its 7,038 records contain all 47 selected stanzas. The existing base index supplied all 18 other Ubuntu records. Verify the compressed and decompressed hashes and signed release binding. The alternative November pair stays unadopted. Local gpg is distinct from target gpgv. Current revocation freshness is unproven.

## Return and limits

Report the actual tool, model and session identifiers where exposed, source inspected, exact commands, counts, failures, limitations, concrete reproducers and severity. Give separate verdicts for A and B. Record the calendar, environment and database zone. Treat new issues separately from the existing external ledger. Never mark a current finding closed based on the writer’s results.

Use disposable, synthetic fixtures only. Read-only source. No private inputs, live accounts, external uploads, workflow dispatch, privileged commands, installation, credential release, staging activation, merges, supplier or Shopify operations. No change to host permissions, source, policy or test floors.
