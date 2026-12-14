"""
"How this narrative was built" — concept-page generator (2026-12-13)
====================================================================
Tarek's commonality direction: show how an event's narratives get BUILT,
foregrounding what they share rather than how they divide. This emits a
static concept page from PUBLISHED data only (the event JSON + its joined
traces) — nothing hand-invented, zero API cost.

    python mockups/build_narrative_concept.py   # writes mockups/narrative-built-concept.html

Concept structure (read bottom-up from common ground):
  1. The shared foundation — verified facts every framing accepts, plus the
     amber "repeated by all, unverified" strip
  2. The fork — the same facts, N different questions
  3. The build — per framing: question -> claim -> builders -> origin trace
     (when joined) -> what it leaves out AND which sibling framing covers it
  4. The commonality ledger — what is shared, where they genuinely part,
     and the honest negative (computed, not asserted)
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EVENT_ID = "5b28014bb2d7"
SITE = "https://tributary.tools"


def _trim(s, n):
    s = (s or "").strip()
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def build_data():
    ev = json.loads((ROOT / "gallery" / "events" / f"{EVENT_ID}.json").read_text(encoding="utf-8"))
    sf = ev.get("shared_foundation") or {}

    framings = []
    for fr in ev.get("framings") or []:
        fid = fr.get("fingerprint_id") or ""
        trace = None
        if fid:
            tp = ROOT / "gallery" / "traces" / f"{fid}.json"
            if tp.exists():
                fp = json.loads(tp.read_text(encoding="utf-8"))
                g = (fp.get("genealogy") or {}).get("lexical") or {}
                log = g.get("attestation_log") or []
                first = next((a for a in log
                              if a.get("instance_id") == g.get("primary_origin_id")),
                             log[0] if log else {})
                trace = {
                    "id": fid,
                    "anchor": g.get("first_attested_date") or "",
                    "first_author": first.get("author") or "",
                    "first_title": _trim(first.get("source_title"), 80),
                    "n_uses": len(log),
                }
        framings.append({
            "name": fr.get("name") or "",
            "short": fr.get("short_label") or "",
            "question": fr.get("question") or "",
            "claim": fr.get("traceable_claim") or fr.get("key_claim") or "",
            "tone": fr.get("tone") or "",
            "carriers": [{"name": c.get("name") or "", "role": c.get("amplifier_role") or "mention",
                          "date": c.get("date") or ""} for c in (fr.get("carriers") or [])],
            "omissions": [{"what": _trim(o.get("what_is_missing"), 120),
                           "found_in": o.get("found_in_framing") or ""}
                          for o in (fr.get("omissions") or [])],
            "trace": trace,
        })

    # Commonality ledger numbers — computed from the data, never asserted.
    omission_links = sum(len(f["omissions"]) for f in framings)
    covered_links = sum(1 for f in framings for o in f["omissions"] if o["found_in"])
    carrier_framings = {}
    for f in framings:
        for c in f["carriers"]:
            carrier_framings.setdefault(c["name"], set()).add(f["name"])
    bridges = sorted(n for n, fs in carrier_framings.items() if len(fs) > 1)

    return {
        "event_id": EVENT_ID,
        "event": ev.get("event") or "",
        "event_date": ev.get("event_date") or "",
        "coverage_as_of": ev.get("coverage_as_of") or "",
        "verified": [{"text": f.get("statement") or "", "note": _trim(f.get("note"), 90)}
                     for f in sf.get("verified_facts") or []],
        "unverified": [{"text": f.get("statement") or "", "note": _trim(f.get("note"), 90)}
                       for f in sf.get("unverified_shared_claims") or []],
        "disagreements": list(sf.get("points_of_disagreement") or []),
        "summary": sf.get("summary") or "",
        "framings": framings,
        "ledger": {
            "n_framings": len(framings),
            "n_verified": len(sf.get("verified_facts") or []),
            "n_unverified": len(sf.get("unverified_shared_claims") or []),
            "n_disagreements": len(sf.get("points_of_disagreement") or []),
            "omission_links": omission_links,
            "covered_links": covered_links,
            "n_carriers": len(carrier_framings),
            "bridges": bridges,
        },
        "site": SITE,
    }


TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>How this narrative was built — concept mock · Tributary</title>
<style>
  :root { --teal: #1f7a68; --teal-dark: #1f6f5c; --ink: #1a1a1a; --paper: #fcfcfb;
          --amber: #8a5a06; --amber-bg: #faf3e3; --gray: #666; }
  * { box-sizing: border-box; }
  body { font-family: Georgia, 'Times New Roman', serif; background: var(--paper);
         color: var(--ink); margin: 0; line-height: 1.55; }
  .wrap { max-width: 980px; margin: 0 auto; padding: 2rem 1.2rem 4rem; }
  .eyebrow { font-family: Verdana, sans-serif; font-size: 0.68rem; letter-spacing: 0.14em;
             text-transform: uppercase; color: var(--gray); }
  .eyebrow .mock { background: var(--amber-bg); color: var(--amber); padding: 0.1rem 0.5rem;
                   border-radius: 3px; margin-left: 0.5rem; }
  h1 { font-size: 1.9rem; margin: 0.4rem 0 0.2rem; line-height: 1.2; }
  .event-line { font-size: 1.02rem; color: #333; margin: 0.5rem 0 0; }
  .meta { font-family: Verdana, sans-serif; font-size: 0.72rem; color: var(--gray); margin-top: 0.4rem; }
  .lede { font-size: 1.05rem; color: #333; margin: 1.6rem 0 0; font-style: italic; }

  .stage-label { font-family: Verdana, sans-serif; font-size: 0.7rem; letter-spacing: 0.12em;
                 text-transform: uppercase; color: var(--teal-dark); margin: 2.6rem 0 0.6rem;
                 display: flex; align-items: center; gap: 0.6rem; }
  .stage-label::after { content: ""; flex: 1; height: 1px; background: #ddd; }
  .stage-sub { font-size: 0.92rem; color: var(--gray); margin: -0.2rem 0 0.9rem; }

  .foundation { border: 2px solid var(--ink); border-radius: 6px; padding: 1.1rem 1.3rem; background: #fff; }
  .foundation h2 { font-family: Verdana, sans-serif; font-size: 0.78rem; letter-spacing: 0.1em;
                   text-transform: uppercase; margin: 0 0 0.6rem; }
  .fact { margin: 0.35rem 0; padding-left: 1.4rem; position: relative; font-size: 0.97rem; }
  .fact::before { content: "✓"; position: absolute; left: 0.1rem; color: var(--teal); font-weight: bold; }
  .fact .note { color: #999; font-size: 0.8rem; font-family: Verdana, sans-serif; }
  .unverified { background: var(--amber-bg); border-radius: 4px; padding: 0.7rem 1rem; margin-top: 0.9rem; }
  .unverified h3 { font-family: Verdana, sans-serif; font-size: 0.68rem; letter-spacing: 0.1em;
                   text-transform: uppercase; color: var(--amber); margin: 0 0 0.4rem; }
  .unverified .fact::before { content: "~"; color: var(--amber); }
  .floor-note { font-size: 0.9rem; color: var(--gray); margin-top: 0.8rem; font-style: italic; }

  .fork-svg { display: block; width: 100%; height: 70px; margin: 0.2rem 0 0; }
  .questions { display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 0.7rem; }
  .qcard { border: 1.5px solid var(--teal); border-radius: 6px; padding: 0.6rem 0.75rem; background: #fff; }
  .qcard .short { font-family: Verdana, sans-serif; font-weight: bold; font-size: 0.78rem;
                  color: var(--teal-dark); }
  .qcard .q { font-style: italic; font-size: 0.84rem; color: #333; margin-top: 0.3rem; }

  .build { border: 1px solid #ddd; border-left: 4px solid var(--teal); border-radius: 6px;
           background: #fff; padding: 1rem 1.2rem; margin: 1rem 0; }
  .build .bh { display: flex; align-items: baseline; gap: 0.6rem; flex-wrap: wrap; }
  .build .short { font-family: Verdana, sans-serif; font-weight: bold; font-size: 0.86rem;
                  color: var(--teal-dark); }
  .build .fname { font-family: Verdana, sans-serif; font-size: 0.7rem; color: var(--gray); }
  .step { margin: 0.7rem 0 0; }
  .step-label { font-family: Verdana, sans-serif; font-size: 0.64rem; letter-spacing: 0.1em;
                text-transform: uppercase; color: var(--gray); }
  .question-text { font-style: italic; font-size: 1rem; }
  .claim-text { border-left: 3px solid #ccc; padding: 0.2rem 0 0.2rem 0.8rem; font-size: 0.96rem; color: #222; }
  .carrier-row { font-size: 0.9rem; margin: 0.25rem 0; }
  .role-chip { font-family: Verdana, sans-serif; font-size: 0.62rem; text-transform: uppercase;
               letter-spacing: 0.05em; padding: 0.08rem 0.45rem; border-radius: 999px;
               background: #eaeaea; color: #555; white-space: nowrap; margin-right: 0.35rem; }
  .role-chip.originator { background: #fad7d1; color: #832018; }
  .role-chip.early-amplifier { background: #f7e0bb; color: #6a4308; }
  .role-chip.mass-amplifier { background: #fae7b8; color: #6a4d06; }
  .role-chip.institutional-adoption { background: #cfe0ee; color: #1b486f; }
  .role-chip.critic { background: #e2d2ec; color: #4a275a; }
  .carrier-date { color: #999; font-size: 0.78rem; font-family: Verdana, sans-serif; }
  .origin-box { background: #f0f7f5; border: 1px solid var(--teal); border-radius: 5px;
                padding: 0.55rem 0.8rem; font-size: 0.88rem; margin-top: 0.4rem; }
  .origin-box a { color: var(--teal-dark); font-weight: bold; text-decoration: none; }
  .origin-box a:hover { text-decoration: underline; }
  .no-origin { color: #999; font-size: 0.84rem; font-style: italic; margin-top: 0.4rem; }
  .covered-row { font-size: 0.86rem; margin: 0.25rem 0; color: #444; }
  .covered-row .sib { font-family: Verdana, sans-serif; font-size: 0.72rem; color: var(--teal-dark);
                      font-weight: bold; }

  .ledger { border: 2px solid var(--ink); border-radius: 6px; background: #fff; padding: 1.1rem 1.3rem; }
  .ledger h2 { font-family: Verdana, sans-serif; font-size: 0.78rem; letter-spacing: 0.1em;
               text-transform: uppercase; margin: 0 0 0.6rem; }
  .ledger p { margin: 0.5rem 0; font-size: 0.97rem; }
  .big { font-size: 1.25rem; font-weight: bold; color: var(--teal-dark); }
  .disagreement { margin: 0.3rem 0; padding-left: 1.3rem; position: relative; font-size: 0.92rem; color: #333; }
  .disagreement::before { content: "⇄"; position: absolute; left: 0; color: #999; }

  footer { margin-top: 2.5rem; font-family: Verdana, sans-serif; font-size: 0.72rem; color: var(--gray);
           border-top: 1px solid #ddd; padding-top: 0.8rem; }
  footer a { color: var(--teal-dark); }
</style>
</head>
<body>
<div class="wrap" id="app"></div>
<script>
const DATA = __DATA__;

const esc = s => String(s == null ? '' : s)
  .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

function forkSvg(n) {
  // Decorative connectors: one stem fanning into n branches (pure geometry,
  // no labels — the question cards below carry the content).
  const w = 980, h = 70, x0 = w / 2;
  const xs = Array.from({length: n}, (_, i) => (w / n) * (i + 0.5));
  const paths = xs.map(x =>
    `<path d="M ${x0} 4 C ${x0} 40, ${x} 30, ${x} ${h - 4}" fill="none" stroke="#1f7a68" stroke-width="2" opacity="0.75"/>`
  ).join('');
  return `<svg class="fork-svg" viewBox="0 0 ${w} ${h}" preserveAspectRatio="none" aria-hidden="true">${paths}</svg>`;
}

function render() {
  const d = DATA, L = d.ledger;
  const traceUrl = id => `${d.site}/fingerprint_viewer.html?load=gallery/traces/${id}.json`;
  const eventUrl = `${d.site}/fingerprint_viewer.html?load=gallery/events/${d.event_id}.json`;

  const foundation = `
    <div class="stage-label">Stage 1 · The shared foundation</div>
    <div class="stage-sub">Before the narratives diverge, every one of them is built on the same floor.</div>
    <div class="foundation">
      <h2>Every framing accepts all of this</h2>
      ${d.verified.map(f => `<div class="fact">${esc(f.text)}${f.note ? ` <span class="note">(${esc(f.note)})</span>` : ''}</div>`).join('')}
      <div class="unverified">
        <h3>Repeated by all ${esc(String(L.n_framings))} framings — still unverified</h3>
        ${d.unverified.map(f => `<div class="fact">${esc(f.text)}${f.note ? ` <span class="note">(${esc(f.note)})</span>` : ''}</div>`).join('')}
      </div>
      <div class="floor-note">If you only read one framing's coverage, you still got every line above. The floor is common property.</div>
    </div>`;

  const fork = `
    <div class="stage-label">Stage 2 · The fork</div>
    <div class="stage-sub">The same facts, ${esc(String(L.n_framings))} different questions. A framing is the question it asks — not a side.</div>
    ${forkSvg(d.framings.length)}
    <div class="questions">
      ${d.framings.map(f => `<div class="qcard"><div class="short">${esc(f.short)}</div><div class="q">${esc(f.question)}</div></div>`).join('')}
    </div>`;

  const builds = `
    <div class="stage-label">Stage 3 · The build</div>
    <div class="stage-sub">How each question hardened into a claim, who built it, where its phrasing came from — and which <em>sibling framing</em> carries what it leaves out.</div>
    ${d.framings.map(f => `
      <div class="build">
        <div class="bh"><span class="short">${esc(f.short)}</span><span class="fname">${esc(f.name)}${f.tone ? ' · tone: ' + esc(f.tone) : ''}</span></div>
        <div class="step"><span class="step-label">The question</span><div class="question-text">${esc(f.question)}</div></div>
        <div class="step"><span class="step-label">…hardens into a claim</span><div class="claim-text">${esc(f.claim)}</div></div>
        <div class="step"><span class="step-label">Built by</span>
          ${f.carriers.map(c => `<div class="carrier-row"><span class="role-chip ${esc(c.role)}">${esc(c.role)}</span><strong>${esc(c.name)}</strong> <span class="carrier-date">${esc(c.date)}</span></div>`).join('')}
        </div>
        <div class="step"><span class="step-label">Where the phrasing came from</span>
          ${f.trace ? `<div class="origin-box">First recorded use <strong>${esc(f.trace.anchor)}</strong>${f.trace.first_author || f.trace.first_title ? ` — ${esc(f.trace.first_author)}${f.trace.first_author && f.trace.first_title ? ', ' : ''}${esc(f.trace.first_title)}` : ''} · ${esc(String(f.trace.n_uses))} recorded uses · <a href="${esc(traceUrl(f.trace.id))}" target="_blank" rel="noopener">open the origin trace ↗</a></div>`
                    : `<div class="no-origin">No origin trace yet — one can be requested from the event page.</div>`}
        </div>
        <div class="step"><span class="step-label">What it leaves out — covered by its siblings</span>
          ${f.omissions.map(o => `<div class="covered-row">${esc(o.what)} <span class="sib">→ ${esc(o.found_in || '?')}</span></div>`).join('')}
        </div>
      </div>`).join('')}`;

  const bridgeLine = L.bridges.length
    ? `<strong>${esc(String(L.bridges.length))}</strong> carrier${L.bridges.length === 1 ? '' : 's'} build${L.bridges.length === 1 ? 's' : ''} more than one framing (${L.bridges.map(esc).join(', ')}).`
    : `<strong>Zero</strong> of the ${esc(String(L.n_carriers))} recorded carriers appears in more than one framing — in this event the builders are siloed, and the common ground lives in the <em>facts</em>, not the <em>voices</em>.`;

  const ledger = `
    <div class="stage-label">Stage 4 · The commonality ledger</div>
    <div class="ledger">
      <h2>What the ${esc(String(L.n_framings))} narratives share</h2>
      <p><span class="big">${esc(String(L.n_verified))}</span> verified facts accepted by every framing ·
         <span class="big">${esc(String(L.n_unverified))}</span> more claims repeated by every framing (unverified) ·
         <span class="big">${esc(String(L.covered_links))} of ${esc(String(L.omission_links))}</span> recorded gaps in one framing are covered by a sibling — together they see what none sees alone.</p>
      <p>${bridgeLine}</p>
      <h2 style="margin-top:1rem;">Where they genuinely part</h2>
      ${d.disagreements.map(x => `<div class="disagreement">${esc(x)}</div>`).join('')}
      <p style="color:#555; font-size:0.9rem; font-style:italic;">Mostly questions of judgment — justification, policy, motive — resting on the unverified factual hinges above, not on different accounts of what happened.</p>
    </div>`;

  document.getElementById('app').innerHTML = `
    <div class="eyebrow">Tributary · How this narrative was built<span class="mock">concept mock — real published data</span></div>
    <h1>One event. ${esc(String(L.n_framings))} narratives. The same floor.</h1>
    <div class="event-line">${esc(d.event)}</div>
    <div class="meta">Event date ${esc(d.event_date)} · coverage captured as of ${esc(d.coverage_as_of)} · <a href="${esc(eventUrl)}" target="_blank" rel="noopener" style="color:var(--teal-dark);">full event analysis ↗</a></div>
    <p class="lede">This page reads bottom-up: it starts from what every narrative shares, and only then shows how each was built.</p>
    ${foundation}${fork}${builds}${ledger}
    <footer>Concept mock generated ${esc(d.generated)} from published JSON (event ${esc(d.event_id)} + its joined origin traces) by mockups/build_narrative_concept.py — no content was hand-written.
    All counts are computed from the data. · <a href="${esc(d.site)}" target="_blank" rel="noopener">tributary.tools</a></footer>`;
}
render();
</script>
</body>
</html>
"""


def main():
    import datetime
    data = build_data()
    data["generated"] = datetime.date.today().isoformat()
    html = TEMPLATE.replace("__DATA__", json.dumps(data, ensure_ascii=False, indent=1))
    out = ROOT / "mockups" / "narrative-built-concept.html"
    out.write_text(html, encoding="utf-8")
    print(f"wrote {out}")
    lg = data["ledger"]
    print(f"framings={lg['n_framings']} verified={lg['n_verified']} unverified={lg['n_unverified']} "
          f"omission_links={lg['covered_links']}/{lg['omission_links']} carriers={lg['n_carriers']} "
          f"bridges={lg['bridges'] or 'none'}")


if __name__ == "__main__":
    main()
