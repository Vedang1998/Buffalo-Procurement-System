# Order desk reconnect, product selection and browser validation

One read-only Claude Code review is requested for `Vedang1998/Buffalo-Procurement-System`.
No independent reviewer has been invoked for these changes. The writer's checks
are evidence for review. Acceptance remains open.

Use disposable checkouts of the exact commits below. Verify the parent chain,
tree IDs, changed paths and bytes against the [continuation manifest](dec18-order-desk-continuation.json)
with SHA-256 `543370650f2308c7e75af7bca535d71443438f2891687c45e8057e0ed9bb1b3f`. The branch tip may contain newer documentation.
Never substitute its contents for an exact target.

| Scope | Commit | Tree |
| --- | --- | --- |
| Baseline | `1e4a76aa95076cab1035fddafc4741db38d92555` | `e4dcafd9671748f46560ed0384072757908d8127` |
| Clock and replay | `2c5e6ef6be338dee425f72016e879b4e7ba53384` | `c25a62973ad0bd7daac0ee6dcee96fe5af959ace` |
| Product choices and draft display | `371a2c4575627f9115539b2407363e255b9e967d` | `ea7ce9a46b9b914f8b7eaf1c026278244c4688fe` |
| Browser audit | `c48f8d3f8583556c91c327febb1d2e1f586a4332` | `499cf5ea003d245d685a524e10a8068f87d87a32` |
| Cleanup and cumulative target | `fb0923c6073b45583cda7f048dc174c103eeae3c` | `a1d5ba9b61623dbf798aec2a0183afe443e4a8a0` |

The [earlier brief](dec18-order-desk-review.md), SHA-256
`c9a1c052a96e6591e865dae2a063fb936470b83bd0444657fca2a70041e26d6c`,
defines two unresolved scopes, the original desk and the narrow November
signature repair. Include those in this single review. Report separately on
the old source, each new delta and the signature repair. Retain all earlier
findings at their exact targets in the [external ledger](findings.json).
The original signed index was recovered without changing the pins.

## What to verify

1. On PostgreSQL 16, compare new input manifests across separate connections
   with different time zones. Include a non-whole-hour offset, a repeated local
   hour, the same instant expressed differently, a changed instant, altered
   stock, changed prices, an unknown zone marker and an error during capture.
   Verify nested selection timestamps, rollback, exact caller settings,
   vendor calendars, original hashes and no alternate hash retry. Prepare an
   unmarked run using the baseline, then try it in both the original zone
   and a different one. Old evidence must remain byte-identical.
2. Review the attested synthetic catalog and the exact Variant ID used in the
   locked transaction. Check stale titles, sizes, SKUs, selected states, repeated
   fields, altered inputs, markup, a serialization retry, and disabled or missing
   attestation. Ensure a 101-product catalog shows no partial list. Exercise the
   manual path separately. No checkbox should start selected. Check CSRF,
   authenticated identity and the gateway's form and size limits.
3. Reconcile quantities, quoted case costs and loose costs with the fingerprinted
   preview, decisions, vendor DRAFTs and downloads. Verify zero orders on
   rejection, no filler, one minimum fee, exclusions applying only to that
   run and the original exception count retained. Repeat the same confirmation
   in two sessions. After an edit and separate material confirmation, the
   conflicting outstanding ACCEPT must fail. Both sessions building from the
   same review must yield a single set of artifacts.
4. Exercise the private browser audit with synthetic fixtures. Review every
   target before resume. Validate the per-audit lexical identity, immutability,
   missing reporter, a pre-existing lookalike and an unrelated audit. Verify
   the blank target has one active guarded session before same-origin
   navigation. Check blocked popup and nested-worker timers, socket attempts,
   an empty second listener and a failed audit on deliberate detachment.
   Verify the ordinary authenticated and disabled-auth browser paths separately.
5. Review only the new cleanup delta after the browser commit. Exercise
   second allocation failure, early source refusal, both transient cleanup
   failures, persistent failure and directory replacement. The other owned
   tree still needs a cleanup attempt. A changed directory must be preserved.
   Check descriptor closure, unchanged host permissions, pre-publish cleanup
   failure, post-rename durability failure and preservation of the existing
   publication. The local Git owner check refuses before the successful
   assembly path, which still requires an appropriate host.

## Business controls

| Independent synthetic scenario | Reconciliation |
| --- | --- |
| Six chosen products from seven | Three mapping batches, seven mapping decisions, five selections and two run-only exclusions. Four reviews produced two accepts, one edit and one rejection. |
| Two vendors with development forecast V2 | Southern 1001 at six cases for $180. Western 4001 at two cases for $84 and 4002 for $18. Western adds $7 once. Total $289. Two CSVs and one 14-member packet match before and after restart, restore and recovery restart. |
| Single-vendor material edit | Two cases at $30 for $60. One 12-member packet. |
| Reconnect and duplicate submissions | One quoted case at $10.01 plus a $5 fee. The second vendor has one $120 case and two loose units at $10. Total $155.01. Two vendor CSVs and a 13-member packet. |

Use the commands and per-source results in the manifest. The local authoritative
gate remains open. Rerun the full wrapper and startup on a supported isolated
host with the documented prerequisites. Keep setup failures and unexecuted checks
visible. Report actual reviewer identity and session where available, source,
commands, evidence, unsupported checks, severity, reproducers and dispositions.
Code review cannot authorize installation or buying.

Use read-only source and disposable synthetic fixtures. No candidate writes,
private data, credentials, operational purchase, upload, workflow dispatch,
privileged changes, staging activation, deployment, merge or Shopify action.
