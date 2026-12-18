"""Server-rendered Monday views. No client-side decisions, storage or pricing."""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from html import escape

from .draft_po import DraftPoError


def text(value: object) -> str:
    return escape(str(value)) if value not in (None, "") else "—"


def quantity(value: object) -> str:
    """Trim display padding only. Never round fractional need up to a pack."""
    try:
        n = Decimal(str(value))
    except InvalidOperation:
        return "—"
    if not n.is_finite() or abs(n.adjusted()) > 30:
        return "—"
    whole, _, fraction = format(n, "f").partition(".")
    return whole + ("." + fraction.rstrip("0") if fraction.rstrip("0") else "")


def header(title: str, *, home: str, nav: str = "") -> str:
    menu = f"<details class='menu'><summary>All tools</summary>{nav}</details>" if nav else ""
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{text(title)} · Buffalo House</title><style>{STYLE}</style></head><body>
<a class="skip" href="#content">Skip to main content</a>
<header><a class="brand" href="{text(home)}">Buffalo House</a>
<span class="section-name">Procurement</span><span class="tag">Internal drafts</span>
{menu}</header><main id="content">"""


END = "</main></body></html>"


def product_picker(products: dict) -> str:
    rows = "".join(
        f"""<label class="choice-row">
<input type="checkbox" name='picked_product' value='{text(key)}' data-variant-id='{text(variant_id)}' autocomplete="off">
<span><strong>{text(name)} · {text(size)}</strong>
<small>Variant {text(variant_id)} · SKU {text(sku)}</small></span></label>"""
        for key, (variant_id, name, size, sku) in products.items()
    )
    manual = """<label class="wide">Shopify Variant IDs
<small>Separate exact IDs with commas.</small>
<input name='variant_ids' autocomplete='off'"""
    if not rows:
        return manual + " required></label>"
    return f"""<fieldset class="wide pick"><legend>Choose products</legend>
<p class="detail">Select the items to review. Supplier, pack and price checks follow.</p>
<div class="choice-list">{rows}</div></fieldset>
<details class="wide manual"><summary>Or enter exact Variant IDs</summary>
<p class="detail">Leave the product list unchecked when entering IDs.</p>
{manual}></label></details>"""


def price_basis(cases: int, loose: int, units: int, case_price: object, unit_cost: object) -> str:
    """Describe the recorded price basis. Do not recalculate or round the line."""
    if not units:
        return "No units ordered"
    if cases and case_price is None:
        return f"{text(units)} units × ${text(unit_cost)}"
    parts = []
    if cases:
        parts.append(f"{text(cases)} case{'s' if cases != 1 else ''} × ${text(case_price)}")
    if loose:
        parts.append(f"{text(loose)} loose × ${text(unit_cost)}")
    return " + ".join(parts)


def progress(run: dict, review: dict, drafts: dict, *, can_review: bool, can_build: bool) -> str:
    open_blocks = [b for b in run["blockers"] if not b.get("excluded")]
    pending = [i for i in review["items"] if i["decision_id"] is None]
    done = len(review["items"]) - len(pending)
    count = len(drafts["drafts"])
    action = ""
    if can_review and open_blocks:
        action = f"<a class='cta' href='#block-{int(open_blocks[0]['exception_id'])}'>Check blocker ↓</a>"
    elif can_review and pending:
        action = f"<a class='cta' href='#item-{int(pending[0]['recommendation_id'])}'>Next decision ↓</a>"
    elif can_build:
        action = ("<a class='cta' href='#files'>View downloads ↓</a>"
                  if run["workflow_stage"] == "PACKET_BUILT"
                  else "<a class='cta' href='#build'>Review drafts ↓</a>")
    return f"""<div class="overview"><div>
<p class="eyebrow">Monday procurement · {text(run["business_date"])}</p>
<div class="headline">Order desk</div></div>{action}</div>
<nav class="counts" aria-label="Run progress">
<a href="#blockers">{len(open_blocks)} open blocker{'s' if len(open_blocks) != 1 else ''}</a>
<a href="#decisions">{len(pending)} left to review</a>
<a href="#decisions">{done} reviewed</a>
<a href="#drafts">{count} vendor draft{'s' if count != 1 else ''}</a>
<a href="#files">Downloads</a></nav>"""


def item_metrics(item: dict) -> str:
    metrics = item["metrics"] or {}
    offer = metrics.get("frozen_offer_evidence") or {}
    facts = (
        ("Available", metrics.get("available_units")),
        ("Trusted incoming", metrics.get("trusted_incoming_units")),
        ("Target", metrics.get("target_units")),
        ("Need before rounding", metrics.get("raw_need_units")),
    )
    cards = "".join(
        f"<div><span>{label}</span><strong>{quantity(value)}</strong></div>"
        for label, value in facts
    )
    horizon = quantity(metrics.get("forecast_horizon_days"))
    limits = metrics.get("development_forecast_evidence") or {}
    confidence = (" · Confidence " + text(limits["confidence"])) if limits.get("confidence") else ""
    return f"""<div class="metrics">{cards}</div>
<p class="detail">Frozen forecast · {quantity(metrics.get("forecast_units"))} units
over {horizon} days{confidence}</p>
<p class="detail">Pack · {quantity(offer.get("shopify_units_per_case"))} sellable units
/ {quantity(offer.get("qualifying_units_per_case"))} qualifying units per case</p>"""


def decision_form(run_id: str, fingerprint: str, item: dict) -> str:
    rec = int(item["recommendation_id"])
    vendor_terms = item["metrics"].get("frozen_vendor_terms") or {}
    loose = vendor_terms.get("loose_order_allowed")
    locked = " readonly" if loose is False else ""
    guidance = " · Full cases only" if loose is False else ""
    return f"""<form class="choice" method='post' action='{text(run_id)}/recommendations/{rec}/review'>
<input type='hidden' name='expected_input_fingerprint' value='{text(fingerprint)}'>
<label>Decision for Variant {text(item['variant_id'])}
<select name='action' required>
<option value='' selected>Choose a decision</option>
<option value='ACCEPT'>Accept recommendation</option>
<option value='EDIT_QUANTITY'>Edit quantity</option>
<option value='REJECT'>Reject for this run</option></select></label>
<div class="amounts"><label>Cases
<input type='number' min='0' step='1' inputmode='numeric' name='approved_cases' required
value='{int(item['recommended_cases'])}'></label>
<label>Loose units
<input type='number' min='0' step='1' inputmode='numeric' name='approved_loose_units' required{locked}
value='{int(item['recommended_loose_units'])}'></label></div>
<small class="amount-help">Choose Edit quantity to change these values{guidance}.</small>
<label>Note <small>Required for edits and rejections</small>
<input name='comment' autocomplete='off'></label>
<input type='hidden' name='actor' value='browser-value-ignored'>
<label>Review token <input type='password' name='review_token' autocomplete='current-password' required></label>
<p class="reject-warning">Rejection records zero units immediately. It cannot be undone.</p>
<button type='submit'><span class='preview-action'>Preview decision</span><span class='reject-action'>Reject and record zero units</span></button>
</form>"""


def decision_identity(item: dict, comment: str, action: str) -> str:
    note = f"<p class='note'>Your note<br><strong>{text(comment)}</strong></p>" if comment else ""
    return f"""<section class="identity">
<div class="eyebrow">{text(item['vendor_name'])} · {text(action)}</div>
<h2>{text(item['product_title'])} · {text(item['variant_title'])}</h2>
<p>Variant {text(item['variant_id'])} · Supplier SKU {text(item['supplier_sku'])}</p>
{note}</section>"""


def draft_breakdown(run_id: object, preview: dict, queue: dict) -> str:
    """Join names to the exact signed-off lines, never by title or row order."""
    if (
        str(run_id) != str(preview["run_id"])
        or str(run_id) != str(queue["run_id"])
        or preview["input_fingerprint"] != queue["input_fingerprint"]
        or queue["workflow_stage"] != "REVIEWED"
    ):
        raise DraftPoError("The run changed. Reopen the order desk.")
    items = {}
    for entry in queue["items"]:
        if entry["decision_id"] is None:
            raise DraftPoError("An item still needs review.")
        if entry["action"] == "REJECT" or entry["approved_units"] == 0:
            continue
        key = (entry["vendor_id"], entry["variant_id"], entry["recommendation_id"], entry["decision_id"])
        if key in items:
            raise DraftPoError("Duplicate reviewed item in the draft preview.")
        items[key] = entry

    sections = []
    for vendor in preview["vendors"]:
        lines = []
        names = set()
        for line in vendor["lines"]:
            key = (vendor["vendor_id"], line["variant_id"], line["recommendation_id"], line["decision_id"])
            item = items.pop(key, None)
            if (
                item is None
                or item["action"] not in {"ACCEPT", "EDIT_QUANTITY"}
                or item["approved_cases"] != line["cases"]
                or item["approved_loose_units"] != line["loose_units"]
                or item["approved_units"] != line["ordered_units"]
                or item["approved_unit_cost"] != line["unit_cost"]
                or item["approved_case_price"] != line["case_price"]
                or item["approved_merchandise_total"] != line["merchandise_total"]
                or item["approved_loose_order_fee"] != line["loose_order_fee"]
                or item["approved_line_total"] != line["line_total"]
                or item["supplier_sku"] != line.get("supplier_sku", item["supplier_sku"])
            ):
                raise DraftPoError("Draft line differs from its reviewed decision.")
            names.add(item["vendor_name"])
            lines.append(f"""<li><div><strong>{text(item['product_title'])} · {text(item['variant_title'])}</strong>
<small>Variant {text(line['variant_id'])} · Supplier SKU {text(item['supplier_sku'])}</small></div>
<span>{text(line['cases'])} case(s) + {text(line['loose_units'])} loose · {text(line['ordered_units'])} units
<small>{price_basis(line["cases"], line["loose_units"], line["ordered_units"], line["case_price"], line["unit_cost"])}</small>
<small>Loose fee ${text(line['loose_order_fee'])}</small></span>
<strong>${text(line['line_total'])}</strong></li>""")
        if len(names) != 1:
            raise DraftPoError("Vendor name differs across reviewed draft lines.")
        shortfall = ""
        if vendor["below_vendor_minimum"]:
            amount = text(vendor["minimum_shortfall"])
            gap = f"${amount}" if vendor["minimum_type"] == "DOLLAR" else f"{amount} case(s)"
            shortfall = (f"<p class='notice'>{gap} below minimum. The total includes "
                         f"a ${text(vendor['below_minimum_fee'])} minimum fee.</p>")
        sections.append(f"""<section class="vendor-card">
<div class="split"><h2>{text(names.pop())}</h2><strong>${text(vendor['po_total'])}</strong></div>
<small>Vendor {text(vendor['vendor_id'])}</small>
<ul>{''.join(lines)}</ul>{shortfall}
<p>Merchandise ${text(vendor['merchandise_total'])} · Total fees ${text(vendor['delivery_fee'])}</p></section>""")
    if items:
        raise DraftPoError("A reviewed item is missing from the draft preview.")
    return "".join(sections)


# Inline CSS keeps these views self-contained under both existing CSPs.
STYLE = """
:root {
  --ink:#222b48; --cream:#f4f2ed; --paper:#f9f7f1; --gold:#ffcd02;
  --muted:#5b6275; --blue:#1f6fa8; --edge:2px solid var(--ink);
  --rule:1px solid #c9cbd1; --green:#1e7b3a;
}
* {box-sizing:border-box}
html {scroll-padding:18px}
body {margin:0; background:var(--cream); color:var(--ink); font:16px/1.45 Inter,system-ui,sans-serif;
      overflow-wrap:anywhere; font-variant-numeric:tabular-nums}
main,header {max-width:1232px; margin:auto; padding:0 24px}
main {padding-bottom:64px}
header,.overview,.split,.counts,.amounts,.brand {display:flex; align-items:center; gap:12px}
header {min-height:74px; border-bottom:var(--edge); position:relative}
a {color:var(--blue); text-underline-offset:3px; font-weight:650}
summary,button,select {cursor:pointer}
summary {color:var(--blue); font-weight:700; padding:9px 0}
:focus-visible {outline:3px solid var(--blue); outline-offset:3px}
.skip,.sr {position:absolute; width:1px; height:1px; overflow:hidden; clip-path:inset(50%)}
.skip:focus {width:auto; height:auto; clip-path:none; z-index:3; background:white; padding:8px}
.brand {font:900 24px/1 "Arial Black",system-ui,sans-serif; letter-spacing:-1.1px;
        color:var(--ink); text-decoration:none}
.section-name {border-left:var(--rule); padding-left:14px; font-weight:550}
.tag,.eyebrow,.section-name,.marker {font-size:12px; font-weight:780; text-transform:uppercase;
  line-height:1.4; letter-spacing:.075em}
.tag {margin-left:auto; background:var(--ink); color:white; padding:6px 12px; border-radius:24px}
.menu summary {font-size:14px}
.menu nav {position:absolute; right:16px; top:calc(100% - 5px); background:white; z-index:2;
           padding:16px; max-width:min(600px,92vw); border:var(--edge); box-shadow:4px 4px var(--ink)}
.menu nav a {font-size:14px}
.menu nav {max-height:74vh; overflow:auto}
.warning,.notice,.reject-warning {border-left:4px solid var(--ink); background:#ffe59a;
  padding:10px 14px; margin:16px 0; font-size:14px; font-weight:650}
.selected-offer-authority {background:#c8e3f3}
.overview,.split {justify-content:space-between; flex-wrap:wrap}
.overview {margin:26px 0 16px}
h1,h2,h3,p {margin:0 0 10px}
h1,.headline {font-weight:880; line-height:1.04; letter-spacing:-.045em; font-size:clamp(32px,4vw,50px)}
h1 {margin:24px 0 18px}
h2,h3 {font-size:23px; line-height:1.17; letter-spacing:-.03em; margin:28px 0 14px}
h3 {font-size:19px}
.eyebrow {color:var(--muted); margin-bottom:6px}
small,.detail,.run-meta,.run-id {font-size:14px; line-height:1.45; color:var(--muted)}
.run-meta summary {display:inline-block; padding:4px 0}
.run-meta summary::after {content:" ▾"}
.run-meta [open] summary::after {content:" ▴"}
.run-meta details {display:inline-block}
.run-meta details[open] {display:block}
.run-id {margin:12px 0 3px; font:600 13px/1.3 ui-monospace,monospace; letter-spacing:0}
code,pre,.mono {font:13px/1.5 ui-monospace,monospace}
pre {max-height:300px; overflow:auto; white-space:pre-wrap; padding:10px; background:var(--paper); text-align:left}
.counts {gap:8px; flex-wrap:wrap; margin-bottom:16px}
.counts a,.tag,.marker {display:inline-block}
.counts a,.toggle {font-size:14px; border:1px solid var(--ink); border-radius:30px;
  background:var(--paper); color:var(--ink); padding:8px 14px; text-decoration:none}
.counts a:hover,.toggle:has(:checked) {background:#c8e3f3}
.panel,.identity,.vendor-card,.confirm,.run-list,.data,.card-table>tbody>tr,dl,.grand {
  background:white; border:var(--edge); border-radius:18px; padding:22px; margin:16px 0}
.panel h2,.vendor-card h2,.identity h2,.confirm h2 {margin:4px 0 8px}
form {display:grid; gap:12px}
label {font-weight:680; font-size:14px; min-width:0; display:block}
input,select,button,.cta {font:inherit; color:inherit; padding:10px 12px; min-height:44px;
  border:1.5px solid var(--ink); background:white; border-radius:10px; max-width:100%; font-size:16px}
input,select {display:block; width:100%; font-weight:450; margin-top:4px}
input[readonly] {background:var(--cream); color:var(--muted)}
button,.cta {display:inline-flex; align-items:center; justify-content:center; font-weight:760;
  cursor:pointer; padding:11px 20px; border-radius:40px; background:var(--ink);
  border:var(--edge); color:white; text-decoration:none; text-align:center; line-height:1.2}
button:hover {background:var(--blue)}
.cta,.confirm button,.prepare button {background:var(--gold); color:var(--ink); box-shadow:3px 3px var(--ink)}
.cta:hover,.confirm button:hover,.prepare button:hover {background:#f2c200}
button:active,.cta:active {transform:translate(2px,2px); box-shadow:none}
.prepare {grid-template-columns:repeat(2,minmax(0,1fr)); gap:18px; align-items:end}
.wide {grid-column:1/-1}
.pick {min-width:0; padding:0; margin:0; border:0}
.pick legend {padding:0; font-size:17px; font-weight:760}
.choice-list {display:grid; grid-template-columns:repeat(auto-fit,minmax(min(290px,100%),1fr));
  gap:8px; max-height:332px; overflow:auto; padding:4px}
.choice-row {display:flex; gap:12px; align-items:center; min-width:0; background:var(--paper);
  border:1px solid #bcc0cd; border-radius:12px; padding:12px; min-height:60px; cursor:pointer}
.choice-row input {min-height:0; width:20px; height:20px; flex:none; margin:0; accent-color:var(--ink)}
.choice-row small {display:block; font-size:13px; font-weight:500; margin-top:3px}
.choice-row:has(:checked) {background:#e7f3fa; border-color:var(--ink); box-shadow:inset 0 0 0 1px var(--ink)}
.manual summary {padding:2px 0}
.amounts {align-items:flex-end}
.amounts label {flex:1}
.choice small {font-size:13px; font-weight:480}
.amount-help {margin-top:-6px}
.reject-action,.reject-warning {display:none}
.choice:has(option[value=REJECT]:checked) :is(.reject-action,.reject-warning) {display:block; margin:0}
.choice:has(option[value=REJECT]:checked) .preview-action {display:none}
.choice:has(option[value=EDIT_QUANTITY]:checked) .amounts input:not([readonly]) {background:#e7f3fa}
table {width:100%; text-align:left; border-collapse:collapse; font-size:14px; font-variant-numeric:tabular-nums}
td,th {vertical-align:top; padding:10px; border-bottom:var(--rule)}
th {font-size:13px; background:var(--paper)}
tr:last-child>td {border-bottom:none}
.card-table,.card-table>tbody {display:block}
.card-table>tbody>tr {display:grid; grid-template-columns:minmax(0,1fr) minmax(270px,.55fr);
  gap:6px 28px; grid-template-rows:auto auto 1fr; padding:24px; position:relative}
.card-table>tbody>tr:target,.vendor-card:target {box-shadow:4px 4px var(--ink)}
.card-table>tbody>tr>td {padding:0; min-width:0; border:none; grid-column:1}
.card-table>tbody>tr>td:last-child {grid-column:2; grid-row:1/-1; border-left:var(--rule); padding-left:24px}
.card-table .id {font:580 13px/1.5 ui-monospace,monospace; color:var(--muted)}
.product {display:block; margin:4px 0; font:800 24px/1.15 Inter,system-ui,sans-serif; color:var(--ink); letter-spacing:-.03em}
.supplier {color:var(--muted); font-weight:600}
.suggestion {font-size:19px; margin:12px 0}
.metrics {display:grid; grid-template-columns:repeat(4,1fr); background:var(--cream); border-radius:12px;
          padding:14px; margin:16px 0; gap:12px}
.metrics div {display:flex; flex-direction:column; justify-content:space-between; min-width:0}
.metrics span {font-size:13px; font-weight:570; color:var(--muted)}
.metrics strong {font-size:22px; margin-top:3px}
.facts {table-layout:fixed}
.facts th:first-child {width:26%}
.facts table {table-layout:fixed}
.marker {color:var(--green); margin-bottom:12px}
.note {padding:12px; background:var(--paper); border-radius:10px; white-space:pre-wrap; margin-top:10px}
.toggle {display:inline-flex; align-items:center; gap:8px; cursor:pointer}
.toggle input {display:inline; width:18px; min-height:18px; margin:0; accent-color:var(--ink)}
.toggle:has(:checked)~.card-table>tbody>.recorded {display:none}
.confirm {max-width:720px; margin-inline:auto}
.confirm form {width:100%}
dl {display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1.15fr); gap:0}
dt,dd {min-width:0; padding:12px 0; border-bottom:var(--rule); font-size:15px; margin:0}
dt {color:var(--muted); padding-right:12px}
dd {text-align:right; font-weight:650}
dt:last-of-type,dd:last-of-type {border:0}
.grand {background:var(--ink); color:white; padding:18px 22px; font-size:18px}
.vendor-card ul {list-style:none; padding:0}
.vendor-card li {display:grid; grid-template-columns:1.4fr 1fr auto; align-items:center; gap:18px;
  border-top:var(--rule); padding:12px 0}
.vendor-card .split>strong {font-size:24px}
.vendor-card small {display:block; margin-top:4px}
.data,.run-list {overflow:auto; padding:0}
.data>table,.run-list>table {min-width:760px}
.data td,.data th {overflow-wrap:normal}
.data pre {max-width:300px; overflow-wrap:anywhere}
.data td:first-child,.files td {overflow-wrap:anywhere}
.files table,.run-list table {table-layout:fixed}
.compact {max-width:820px; margin-inline:auto}
.compact h1 {font-size:clamp(27px,4vw,36px)}
@media(max-width:820px) {
  main,header {padding-inline:16px}
  header {gap:10px; min-height:62px}
  .section-name {display:none}
  .brand {font-size:21px}
  .card-table>tbody>tr {grid-template-columns:1fr; gap:8px; padding:16px}
  .card-table>tbody>tr>td:last-child {grid-column:1; grid-row:auto; border:0; padding:16px 0 0; border-top:var(--rule)}
  .metrics {grid-template-columns:repeat(2,1fr)}
  .vendor-card li {grid-template-columns:1fr auto; gap:6px}
  .vendor-card li>div {grid-column:1/-1}
  .prepare {grid-template-columns:1fr}
  .panel,.identity,.confirm,.vendor-card,dl,.grand {padding:16px}
  .facts,.facts>tbody,.facts>tbody>tr,.facts>tbody>tr>td,.facts>tbody>tr>th:first-child {display:block; width:100%}
  .facts>tbody>tr>td {overflow:auto; padding:8px 0}
  .facts table {min-width:460px}
  .files table,.files tbody,.files tr,.files td,.run-list table,.run-list tbody,.run-list tr,.run-list td {
    display:block; min-width:0; width:100%; border:0}
  .files thead,.run-list thead {position:absolute; clip-path:inset(50%); width:1px; height:1px; overflow:hidden}
  .files tr,.run-list tr {padding:12px; border-bottom:var(--rule)}
  .files td,.run-list td {padding:4px; display:grid; grid-template-columns:82px minmax(0,1fr); gap:8px}
  .files td::before,.run-list td::before {content:attr(data-label); color:var(--muted); font-weight:600}
}
@media(max-width:520px) {
  .tag {display:none}
  .menu {margin-left:auto}
  .counts a {padding:7px 10px; font-size:13px}
  .overview {margin-top:20px}
  .cta {width:100%}
  .amounts {gap:10px}
  dt,dd {font-size:14px}
  .detail,.run-meta {font-size:13px}
  .run-meta code {font-size:11px}
  .facts th,.facts td {padding:7px}
}
"""
