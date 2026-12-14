# Tributary Mission Plan — Common Ground & Provenance Loop

> **Status:** Phase 2 — 2a done; 2c (community layer) live; 2d (scale readiness)
> built 2026-10-01 awaiting Worker redeploy; 2b distribution runs friends-first
> alongside. Gate 2 still closes the phase.
> **Last updated:** 2026-10-01
> **How to use this file:** This is the working plan of record. Step through phases in order.
> Every task is a checkbox. Every phase ends in a **gate** — do not proceed past a failed gate
> without logging a decision in the Decision Log. Gates after Phase 1 must be facts about
> *other people's behavior*, not about instrument quality.

---

## The Spine (thesis of record)

**One loop, two halves:**

1. **Provenance (upstream):** trace where narratives come from — first attestation, mutations,
   amplification path. This is the verifiable, defensible layer. It protects the common-ground
   layer from false equivalence (organic concern vs. seeded talking point are structurally
   distinguishable).
2. **Framing overlap (downstream):** show what epistemic circles actually foreground, in their
   own quoted words, and where their framings intersect — the agreement that engagement-driven
   feeds bury. This layer gives provenance data its human meaning and protects it from being
   used as tribal ammunition.

**Hero question:** *"Where did this come from — and what do the bubbles agree on that your
feed never showed you?"*

**Where the halves converge (named by Tarek, 2026-10-19):** narratives form around events,
and the actors who co-carry them form observable bubbles. The far-end product is one
sentence: *"You just read a diagnostic phrase of narrative N, which is carried
overwhelmingly by cluster C"* — a mechanical lookup (phrasing → narrative via the matcher →
carrier cluster via the actor↔narrative graph), delivered in situ by the labeler so no
reader is ever profiled. Three laws travel with it: bubble membership derives only from
observed carrying behavior, never identity labels or imported ratings; "who pushes" is
stated structurally (repeated early-amplifier position, with receipts), never as motive or
coordination; and the offer is the map with its unshown parts — an exit ramp, never a
diagnosis, because "you are in a bubble" trips the same identity immune system that dooms
fact-first correction.

The distant form of the goal, recorded in Tarek's words (2026-10-21): *"provide
transparency into the bubbles that you're in and see how they compare to the bubbles that
others are in."* The comparative half is the common-ground layer rejoining the loop —
seeing another bubble's map, and where it overlaps yours, IS the cross-cutting exposure the
onramps/offramps vision calls for. Standing constraint: "the bubbles you're in" can only
ever be computed from what a person volunteers (a pasted link, an opt-in diet source, a
label met in situ) — never from tracking, which this project does not do.

**Theory of change:** Not mass persuasion. Make provenance and overlap so cheap that
multipliers (journalists, educators, bridging orgs, researchers) can afford to do at scale
what currently takes hours per claim. Shared *methods*, not shared arbiters.

**North-star metric:** cross-line travel — an artifact shared by accounts from more than one
cluster. Not traffic.

**Honesty rule (non-negotiable):** the tool is allowed to report *low* overlap. A tool that
always finds heartwarming common ground is harmony propaganda. Conclusion-neutral cuts both ways.

---

## Park List (explicitly deferred — stop paying attention tax)

| Parked item | Why | Revisit when |
|---|---|---|
| Omission census (RSS/sitemap "what your diet hid") | Failed gate twice; consumer version blocked on diet problem anyway | A diet source exists (extension / follow-graph opt-in) AND census bugs fixed |
| Destination-site-as-product | Nobody browses a corpus; feed-native delivery is the surface | Phase 3 labeler proves feed demand |
| Everything-digest (weekly panorama) | Digest survives but changes job: vehicle for ONE artifact (Common Ground Report) | Post-Phase 3, if capacity allows |
| X/Twitter integration | No third-party context mechanism; API hostile | Treat as screenshot marketing channel only |
| Browser extension | High build cost, brutal distribution | Phase 3 gate passed + demand for personalization |
| Beyond-L/R circles (independent / international / endogenous co-carriage clusters) | Code is N-ready by design (CIRCLES table + `basis` field); the blocker is a defensible membership basis — AllSides only rates the US L/R axis — and Gates 1–2 need artifacts on the one attributable basis in hand. Breaking the L/R mould is an explicit goal (Tarek, 2026-07-09), not a nice-to-have | After Gate 2; endogenous circles (outlets clustered by observed co-carriage of framings, `basis` recorded as such) are the preferred mould-breaker over imported ratings. **2026-10-19: Tarek named this the integration north star** (the Spine's "where the halves converge"): endogenous co-carriage clusters ARE the bubbles; densifiers are the tabled weekly downstream loop + framing↔trace joins; validation path in Phase 4 (cluster-assignment audit) |
| Human contribution layer (reader finds what the automated pass missed — e.g. an earlier attestation — and it enters the record) | Explicit goal (Tarek, 2026-07-10; mission has always been human+AI side by side). The groundwork is DORMANT, not absent: models.py carries Provenance review states (ai_generated → human_confirmed / disputed / consensus), Contribution/Contributor types and settlement rules; the viewer's provenance badges light up human states automatically; earlier-attestation + correction issue templates exist as the v0 intake channel. What's missing is the flow that turns a filed issue into a recorded, credited contribution | **UNPARKED 2026-09-13 → Phase 2c** (see Decision Log): the friends-first 2b cohort satisfies the park condition ("who would actually contribute") in substance, a gate early |
| Sponsor-a-trace payments (Stripe link, no accounts: past the free budget, "$2 runs it now, publishes publicly, carries your credit"). Tarek's call 2026-10-01: wants this as a future option — it funds the project without ads (a stated fear) and inverts the viral-overload problem into a flywheel (demand funds supply; the corpus grows; match rates rise; every future question gets cheaper). Crediting the requester is native grammar — provenance of the question is just more provenance | Building payment infra before there is a demand pulse is effort the free tier doesn't need yet; the graceful-degradation pieces (queue, meter, serves) protect week one without it | The budget meter pegs / the queue is regularly nonempty, or a funding conversation needs a self-serve support mechanism |
| Bring-your-own-API-key lane (journalist/researcher pastes their own Anthropic key; traces run on their bill, never stored). Small build, big safety valve; later becomes the institutional tier (a newsroom funds its own lane) | Same sequencing logic: no power-user demand signal yet; key-handling UX deserves care (never stored, never logged — the privacy posture must match the metrics standard) | First org pilot asks for volume, or sponsor-a-trace ships |
| Wikipedia-style community governance of contributions (explicit goal — Tarek, 2026-09-24: sole-approver is "fine for the moment"; he eventually wants a community model). The machinery is already sketched and deliberately OFF: models.py's Contributor reputation ladder (annotated "Wikipedia-style") and Provenance consensus/settlement rules (confirmations with no disputes settle an element). Graduation path when volume justifies: (1) auto-publish `confirm`s only — they change review state, never content; (2) trusted repeat contributors graduate to lighter review via the ladder; (3) consensus settlement replaces per-item maintainer approval; sole-approver remains the backstop for adds/edits longest | Loosening review before there is a community means one bad actor writes into published traces with the site's credibility attached; the honesty rules (receipts, mechanical checks, visible review states) are load-bearing at every stage. Volume decides, not architecture — the ladder needs real contributors to rank | Real contribution volume (friends round tells us); first candidates: auto-publish confirms once a handful of good-faith contributors exist |

---

## Phase 0 — Write the spine (target: 1 week)

*Mostly thinking. Deliverables are documents, not code.*

- [x] Rewrite one-page thesis (README top / INTRO) around the loop above. Hero question first.
      Move civilizational framing to an "about/mission" page; the tool pages speak specialist.
      (Civilizational framing lives in ABOUT.md — named to avoid collision with MISSION_PLAN.md.)
- [x] Commit the Park List (above) into the repo so it stops being ambient guilt.
      (Lives in this file, which is committed — standalone file judged unnecessary.)
- [x] Write `INCIDENT_PROTOCOL.md`: what we do, publicly, the first time a community decides
      Tributary is enemy infrastructure. Must cover: (a) corrections posture and turnaround,
      (b) tone rules for responding to hostile viral criticism, (c) what we never do
      (litigate motives, issue truth verdicts in self-defense), (d) who/what we point to
      (methodology, error rate, corrections log). Write it now, while calm.
- [x] Define the recognition-gate concept in `METHODOLOGY.md`: circle summaries must pass
      "would members of that circle call this a fair statement of their framing?"
      v0 proxy rule: **circle summaries may contain only quoted language from that circle's
      own sources.** No paraphrased value-attribution.

**Gate 0 (internal):** thesis doc + park list + incident protocol committed. Trivial to pass;
the point is forcing the decisions into writing.

---

## Phase 1 — The existence proof (target: 2–4 weeks)

*Tests the mission's central empirical claim against data we already have: engagement-driven
curation systematically buries agreement between circles. Mostly query-writing, not building.*

### 1a. Circle as a first-class entity (schema work)

- [x] Add `Circle` node type to the graph (start with 2: left-leaning, right-leaning;
      design for N — independent/international later).
      (`circles.py`: CIRCLES table; derivation iterates it, N is a new row.)
- [x] Membership edges: `(:Source)-[:MEMBER_OF {confidence, basis}]->(:Circle)`,
      seeded from existing AllSides labels in `bias_db.py`. Crude is fine for v0;
      record `basis: "allsides_snapshot"` so provenance of the labels themselves is kept.
      (MembershipEdge also records the matched rated entity verbatim + match method +
      snapshot date; conservative identity guards — see Decision Log 2026-07-09.)
- [x] Framing rollup: per event, per circle → framing frequency table
      `(circle, event, framing, n_pieces, n_total, representative_quotes[])`.
      Input is existing multi-frame pipeline output; this is aggregation, not new extraction.
      (`framing_rollup()`, backfilled onto 108 events as `circle_rollup`. Rows also carry
      stance counts — needed so a framing one circle only OPPOSES can't read as shared.)
- [x] Every rollup row carries receipts: URLs + archive links for representative quotes.
      (Quotes carry url + archive_url + date; `--archive` adds lookup-only Wayback links,
      written back onto carriers. No-snapshot URLs stay an honest gap.)

### 1b. The three computations (per event, per capture week)

- [x] **Framing intersection:** framings appearing in BOTH circles, with per-circle rates.
      Output: "framing F appears in a/b left pieces and c/d right pieces" + quotes from each.
      (`common_ground.py: framing_intersection()`. Substantiveness filter: a circle must
      ASSERT the framing (champion/mention); oppose-only carriage lands in a separate
      `contested` list, never in the intersection — see Decision Log 2026-07-09.
      Corpus check: 15/108 events show ≥1 intersection; thin circles flagged on the row.)
- [x] **Convergent claims:** same factual claim asserted by sources in both circles
      (reuse narrative-matcher, filtered cross-circle).
      (`convergent_claims()`: claim units are member outlets' verbatim excerpts (receipts
      built in); matcher embeddings propose cross-circle pairs free; pairs stay CANDIDATES
      unless the stage-2 judge confirms (`--confirm`, batched Haiku, ~$0.001/event) —
      the Gate 1 serving discipline, kept. Validation caught embeddings ranking a
      not-same pair (0.81) above a genuinely-same pair (0.76, Greenland "go home").)
- [x] **Shared-but-buried:** stories covered by both circles but feed-featured by neither.
      (Mirror image of the existing one-side-only query — invert it.)
      (`shared_but_buried()`: coverage = feed carriage OR sitemap match (omission-report
      standard); featuring = feed position ≤ 5; ≥2 rated US outlets per side. Feed-only
      coverage found 0 buried in the validation week — the coverage-evidence choice is
      load-bearing, see Decision Log. 2026-07-09 week: 49 buried of 115 both-circle
      stories; non-circle outlets that DID feature are listed per row.)
- [x] **Claim-age overlay:** attach trace-engine first-attestation dates to intersecting
      framings, so organic long-lived framings are distinguishable from recently seeded ones.
      (`claim_age_overlay()`: basis explicit per attachment — `linked` (framing's own
      fingerprint_id) or `embedding_lead` (≥0.60, never presented as confirmed). Reports
      dates/status/confidence + age-at-event only; the reader judges organic vs. seeded.
      Validation: birthright event attached 5/5 linked; lead path re-found the same
      fingerprints 3/5, 2 honestly unattached. Stale vectors.json refreshed via
      `matcher.py --backfill` (was 15/25 fingerprints).
      Backfilled onto all 108 events as `common_ground` (confirm off — free path).)

### 1c. The artifact

- [x] Draft **Common Ground Report #1** (this is Digest Issue 2 with a new job):
      1. The week's biggest framing intersection (with quotes from both circles)
      2. Convergent claims table
      3. Shared-but-buried stories
      4. One claim-age finding (organic vs. recently-seeded framing, if present)
      5. "What we can't tell you" section (keep this tradition)
      (Draft at `digests/issue-02.md` (2026-07-09), buried-report data shipped alongside.
      Lead exhibits: Odeh decapitation framing + Al Jazeera↔Fox / NBC↔Fox confirmed
      convergences; Le Pen / Farage / Hormuz / Memphis as buried stories. Claim-age
      section honestly empty (no intersecting framing has a trace yet) with the
      birthright 2010 finding shown as capability demo. AWAITING TAREK'S EDITORIAL
      REVIEW — publish is deliberately still unchecked.)
- [x] Apply v0 recognition rule: every circle summary built ONLY from that circle's quotes,
      **in the outlet's own voice** — relayed individual speech (Fetterman-via-CNN,
      Maher-via-Fox, both found in real 1b output) never stands as circle voice; if used
      at all it is explicitly attributed to its speaker. (Rider added to METHODOLOGY
      Principle 4 after Tarek's 2026-07-09 review — see Decision Log. Applied in the
      draft: WSJ-editorial-via-Daily-Beast receipt excluded from circle voice; the
      Fetterman/Maher catch disclosed in the issue's own "what we can't tell you".)
- [x] Publish it.
      (2026-07-10: `digests/issue-02.md` + HTML twin live; gallery resynced with the
      three embedded origin traces, common_ground blocks, and 766 archive links; front
      door leads with the claim-age finding. Insight-first v2 shape after Tarek's
      review: claim-age contrast (24yr / 17yr / 20mo) leads; detail-is-the-product —
      every claim routes to a trace/event page.)

**Gate 1 (internal — THE LAST INTERNAL GATE):** Does measurable, non-trivial overlap exist
in a typical capture week?
- **PASS:** ≥1 substantive framing intersection and ≥1 shared-but-buried story per week,
  survivable by a hostile reader (receipts check out).
- **FAIL:** overlap is thin/trivial. → This is a *finding*. Publish it honestly, then run
  a redirect decision in the Decision Log before building anything else. Do not proceed to
  a labeler built on sand.

---

## Phase 2 — The card + first outward gate (target: 2–4 weeks, may overlap Phase 1 tail)

### 2a. The share artifact

- [x] Card design: **one number leads — claim age.** "Presented as breaking; first attested
      2010." Everything else is tap-through.
      (Instantiated from the approved mockup (design-mockups Mockup 1): headline is the
      age of the earliest attestation — "This narrative is 23 years old." — phrase
      beneath, all detail tap-through. Ages FLOOR (23 at 23.86, never 24) so the number
      can only understate; the plan's sample copy "presented as breaking" was dropped as
      a characterization of intent — the card shows first-attested vs. in-the-news dates
      and lets the contrast speak. The hedge ("earliest found, not provably first ·
      AI-traced, not human-reviewed") ships on the image itself, not just the page.)
- [x] Mini flow visual (origin → circles → today) as the tap-through / screenshot artifact.
      (Built as origin → circle chips → in-the-news, then superseded the same day on
      Tarek's review: the card visual is now the SPREAD-OVER-TIME timeline — the
      approved mockup's original — cumulative step-area, one dot per recorded use,
      origin and in-the-news labeled, dashed event marker. The origin→circles→today
      facts survive as the chart's end labels plus one line of page text; L/R circle
      chips are gone from the visuals — carriers are named without lean labels
      (de-emphasizing the L/R axis is standing direction). Names stay first-party-domain
      gated: the WSJ-editorial-via-Daily-Beast quote drops out, CBS News stands.)
- [x] Auto-generated plain-language summary sentence at the top of EVERY full trace page
      (structural facts only; this is legibility, not verdict).
      (plainSummaryHtml() in the viewer: earliest dated use + who (+ documented-by from
      the URL host), total recorded uses, most recent use, idea-predates-phrasing note
      when true, earliest-found hedge. Deterministic template — no model call; event/
      article/agenda views hide it. Validated over four trace shapes incl. circa dates
      and authorless articles, which are named by outlet domain, not their own headline.)
- [x] Static share-card renderer (OG images) so cards unfurl properly when linked.
      (cards.py: Pillow-rendered 1200×630 PNG + share page carrying og:/twitter: tags,
      at gallery/cards/<id>.{png,html}; the standalone trace JSON publishes to
      gallery/traces/ so the tap-through lands on the full trace — verified rendering
      over HTTP; search index rebuilt. Default card set = traces a published event links
      with claim_age basis "linked"; an embedding_lead attachment never headlines a card
      (1b candidate discipline). Three cards staged: Odeh decapitation (23y), Arctic
      imperative (17y), Trump-crypto foreign money (19mo).)

### 2b. Distribution (native, not broadcast)

- [ ] Post 2–3 cards/week natively on Bluesky. Screenshots elsewhere as marketing.
- [ ] Send Common Ground Report #1 personally to a shortlist of ~8 multipliers.
      Composition: 2 media/disinfo reporters, 2 bridging orgs (e.g., Braver Angels,
      More in Common contact), 2 depolarization/comm researchers, 2 wildcard.
      **The ask is not "use my tool." The ask is: "Is this fair? Is this useful to you?"**
      (Recognition test + distribution in one motion.)
- [ ] Log every reply verbatim in `FEEDBACK_LOG.md`.

### 2c. Community layer (unparked 2026-09-13 — see Decision Log)

*Landing focus + human contributions + provenance-visible visuals. Adds NO gate:
Gate 2 still closes Phase 2 on distribution evidence. 2c exists so the friends-first
2b round doubles as the first-contributors round. v1 policy (Tarek, 2026-09-13):
contributions named by default with anonymous allowed (Wikipedia model); Tarek is
sole approver; nothing publishes unreviewed; zero API cost (mechanical checks only).*

**A. Landing page focus**
- [x] Cut the "More traces" topic cards from the front door (corpus.html and the
      search box remain the catalog paths).
      (Removed 2026-09-13; the .card/.kind styles stay — the search results use them.)
- [x] Restructure the page around the two capabilities — upstream (claim → origin)
      and downstream (event → framings) — each with one exemplar and one action.
      Hero, search box, share-card gallery, and weekly reports stay.
      (2026-09-16 follow-on, Tarek's pre-friends review: the single shared query box
      split into TWO per-capability panels, each with a concept graphic (streams
      converging to one source vs one idea branching out), its own kind-scoped
      search, and a big one-click request button on miss — the old small
      request links were easy to overlook. Each panel sits at the top of its
      section, above its exemplar.)
      (Page order now: search → "Upstream · Where a claim comes from" (carrots trace
      card + trace-your-own action) → "Downstream · How narratives spread around an
      event" (crypto-disclosure framing preview: everyone-agrees strip + 4 of 8
      framing cells with carrier names, floor-not-census caveat on the card) →
      weekly reports → share-card gallery. The small updown callout retired —
      the sections ARE the callout now.)
- [ ] 10-second test during the friends round: a first-time visitor can name both
      capabilities unprompted.

**B. Contribution flow v1**
- [x] Intake on every trace page ("Add what we missed"): two kinds for v1, mapped to
      the existing ContributionKind enum — `add` (earlier attestation: URL + date +
      quote + reason) and `confirm`/`dispute` (an existing element: which element,
      what is wrong or right, receipt). Display-name field, anonymous checkbox;
      contact optional and never displayed.
      (Viewer form 2026-09-13; element picker built from the attestation logs;
      falls back to the issue templates until the Worker redeploy. Same-class
      [hidden]-vs-display bug caught by pixel check and fixed with the July cure.)
- [x] Transport: Cloudflare Worker route (reuse the request path's KV rate-cap
      pattern) → repository_dispatch → GitHub Action.
      (worker.js /contribute: own caps (20/day, 5/IP), field clipping, and the
      PRIVACY SPLIT — contact lives only in Worker KV (90d), never in the dispatch,
      repo, or issue. NEEDS TAREK: redeploy worker.js + create 3 labels — see
      infra/cloudflare-setup.md addendum.)
- [x] The Action runs the existing mechanical verifier on the submission (URL
      reachable, quote-found) and opens a review item. Nothing publishes unreviewed.
      (contribute.py --intake: sync mirror of the pipeline's checks + Wayback
      lookup; review issue labeled contribution-pending carries a human summary,
      the check results, and the machine-readable JSON block. Validated live:
      a real Snopes URL + quote came back "verified — matched fuzzy quote chunk".)
- [x] Approve step: one action that writes the Contribution into the fingerprint's
      ledger (models.py Contribution/Contributor), transitions the target element's
      Provenance (ai_generated → human_confirmed / disputed; new entries
      human_added), credits the display name, commits, deploys.
      (Label approve-contribution = publish; close = decline. contribute.py --apply
      updates EVERY published copy (standalone + event-embedded) so they never
      drift; an earlier-than-earliest add moves first_attested and downgrades
      single-origin → earliest-found. Dry-run validated all three kinds including
      the anonymous earliest-mover and a dispute (provenance → disputed, sticky).)
- [x] Per-trace contributions strip + a public contribution record (git history is
      the ledger — surface it).
      (Strip credits each contribution by kind/name/date + "contribution record →"
      link to the file's commit history; log rows now render the ✎/✓/⚠ provenance
      badges — verified in real renders. Full visual treatment is C's job.)
- [x] METHODOLOGY.md section: a contribution is a claim with receipts — humans get
      verification status and review states too; credit and anonymity policy stated.
      ("Human contributions" section: symmetry rule, kinds, review flow, credit +
      anonymity (Wikipedia model), contact privacy, approval-is-not-a-verdict.)
- [x] Issue templates updated to point at the new flow (they remain the fallback lane).

**C. Provenance-visible visuals** *(follows B — it displays what B creates)*
- [x] Dot vocabulary for provenance on all timelines (viewer + cards): AI-found =
      filled dot (current); human_added / human_confirmed / disputed get visually
      distinct states; legends updated.
      (2026-09-15. Encoding on unspent channels: SHAPE = origin (human-found →
      diamond), RING = review state (green confirmed / dark-green consensus /
      amber disputed), fill stays role, size stays milestone — every combination
      legible. Rings are outer halos with a gap after amber-on-orange proved
      invisible as a plain stroke (caught by pixel check, both surfaces).
      Legends grow the vocabulary only on traces that earned it. Tooltips carry
      "added by <name>" / review state. Same helpers drive trace cards, vs
      cards, and the viewer.)
- [x] Credit surfaces: milestone rail, WHO strip, contributions strip ("earlier
      attestation found by <name>").
      (Milestone rail gains the provenance badge + "found by <name>"; WHO strip
      credits a human-found origin; the strip from B already credits per
      contribution. Validated on a live-rendered test trace where a contribution
      moved the origin: the milestone reads "1980-06 · This phrasing first
      attested · ✎ human · found by Ada Weaver" and the card headline honestly
      re-aged from 33 to 46 years — the loop compounds.)
- [x] Execute Standing Discipline #5 where earned: traces with human review replace
      the blanket "AI-generated, not human-reviewed" with a per-element
      mixed-provenance summary.
      (Viewer footer: "AI-generated narrative trace · N human contributions ·
      R of T log entries carry a human review state — the rest are not yet
      reviewed." Card footer + share-page honesty swap the same way. Blanket
      wording remains wherever no human has touched the trace — it stays true
      there.)
- [x] Eye-catching pass within the P5 honesty rules (no magnitude encoding for
      search-bounded counts).
      (Deliberately restrained: the halo rings and diamonds ARE the eye-catcher —
      they mark exactly the elements with the strongest provenance story, and
      nothing else gained visual weight. No sized bars, no new magnitude
      encodings.)

### 2d. Scale readiness (2026-10-01 — see Decision Log; adds NO gate)

*Answers the existential question Tarek raised before outreach: "if this goes
viral, the caps make the moment of maximum attention the moment of maximum
disappointment." Posture: reading is free and infinite (static corpus); the
generation budget becomes a VISIBLE, FAIR economy where the degraded
experience is "wait", never "no". Payment tiers are designed but parked.*

- [x] Match-and-serve ON in the public request path: `hydrate_store.py` fills
      the CI runner's empty store from `gallery/traces/` (one direction only —
      gallery stays canonical), `matcher.py --backfill` embeds it; the
      workflow installs CPU torch non-fatally (lexical + polarity-judge
      serving works without it). A duplicate request now costs ~a judge call
      (~$0.01), not a generation (~$0.70).
- [x] Serves refund the budget: the workflow detects served-vs-generated and
      the Worker's /complete gives the day-counter slot back — the cap buys
      N NOVEL traces/day, serves are unlimited.
- [x] Queue, don't reject: past the daily cap the Worker queues the request
      (same status id, state `queued`, position returned); per-IP cap stays a
      hard stop (abuse guard, counts queued too). Hourly `queue-drain.yml`
      cron asks the Worker to dispatch oldest-first as budget frees.
- [x] Budget transparency on the ask boxes: public /budget endpoint
      ("N of M free traces left today" / "budget spent — requests queue"),
      queued-state UX in the homepage request flow.
- [x] NEEDS TAREK (done 2026-10-06): worker.js redeployed (queue + /drain +
      /budget + served-refund + new-domain CORS); console budget backstop
      ($150/mo) set; credentials rotated to encrypted Secrets after the PAT
      expired silently + both values surfaced as plaintext Text vars.
      REMAINING at public launch: set Worker env DAILY_CAP=25
      (~$17.50/day worst case; per-IP stays 3).
- [x] Health canary (2026-10-06, after the SECOND silent-death incident):
      Worker /health (secret-gated no-op dispatch proves the PAT; the call
      itself proves callback-secret sync and Worker liveness) + daily
      health-canary.yml also checking site HTTPS and agenda-data freshness
      (<24h); failures open ONE GitHub issue, deduped. NEEDS TAREK: one
      worker.js paste to activate /health.
- [ ] First real-traffic review: after the first spike (or 2 weeks of public
      sharing), read the metrics (served rate, queue depth, daily-cap
      pressure) and re-tune cap + drain cadence on evidence.

### 2e. Densification & graph groundwork (agreed 2026-10-19 — see Decision Log; adds NO gate)

*The tabled upstream/downstream queues plus the bubbles prerequisites, sequenced as four
build batches (target: Oct 26 – Nov 7). Ordering rule: dependency first, compounding value
first — the join and the weekly loop pay interest from the day they exist. Maintainer
checkpoints marked ✋; everything else is review-after.*

**Batch A — receipts & rigor (upstream mechanical; ~2 days; ~free)**
- [x] Embed-recovery pass: flagged placeholder X URL → fetch cited_via article → extract
      embedded status links → sole-match recovers, multi-match disambiguates by snowflake
      date, mismatch refuses and keeps the flag. Built FIRST so the sweep below runs it.
      Extraction patterns structured for t.me / bsky.app to follow (one regex each).
- [x] Guard sweep over the pre-guard corpus (apply-referent-bound pattern: dry-run →
      ✋ review → apply): snowflake dates, one-crown, deny-as-critic, embed-recovery;
      CORRECTIONS rows for any published-output changes.
- [x] Empty-lineage quoted-n-gram retry (one extra die roll before the social rescue).
- [x] Foreign-language license for the archaeology prompts (+ harness fixture).
- [x] Date-precision backfill, conservative (mark year-precision only where deterministic).
- [x] Contribution-flow audit: verify every path into a published trace is
      maintainer-gated (30-minute check; closes the post-Cornell payload surface).
- Validation: deterministic suite extended per pass; full harness; one live known-answer replay.

**Batch B — downstream revival (core; ~2 days; ~$5 one-time)**
- [x] event_date from receipts: backfill the 104 empty dates (cheap describe pass) and
      bound every event_date against its carriers' dates (the Odeh rule as code);
      "coverage as of" display.
- [x] Framing↔trace auto-join: at publish and as a one-time corpus backfill, embed each
      framing's key claims against the trace store (local, free) and judge-confirm only
      top candidates (~$0.01 each, bounded). Today 4/112 events link; this is the graph's
      cross-half edge supply.
- [x] Minimal event quality floor (is_weak_trace analog: <2 framings or zero verified
      carriers → unlisted-but-reachable) — must exist BEFORE the weekly loop can publish
      unattended.

**Batch C — the compounding loops (~2 days build; ~$3/week + ~$0.25/trace ongoing)**
- [x] Weekly downstream loop: agenda top-N (start N=3) → event analyses → quality floor →
      publish ✋ (first two weeks' outputs reviewed by Tarek before the loop runs unattended).
- [x] Trace update pass: maintainer-triggered re-run of the recent window for a chosen
      trace, appending post-anchor instances only — settled history never regenerates.
      First candidates: bioweapons, Hormuz (a known Oct-12 earlier-attestation lead is
      already logged).
- [x] Receipt archiving: Wayback SavePageNow on cited URLs at generation (non-fatal), plus
      a slow background backfill prioritized anchors → crowns → social receipts.
- [x] Surface per-event unverified-carrier ratio in the viewer (the honesty badge
      downstream already has upstream).

**Batch D — graph groundwork (early Nov; free, maintainer-only)**
- [ ] Actor canonicalization registry (per the Phase 4 item): domains mechanically, ✋
      alias merges reviewed.
- [ ] Graph v0 + co-carriage clusters (per the Phase 4 item): ✋ the Talarico entrance
      exam reviewed together; output is an internal report, nothing published.

**Explicitly deferred within this plan:** framing dedupe + any critic-detection build
(sized by the blind audit first); lean-source decision (needs the loop's density);
cluster-facing anything (Phase 4 audit gates it).

**Gate 2 (outward — 8 weeks from first card):**
- **PASS (either):** (a) any single artifact shared by accounts from more than one cluster,
  OR (b) any unsolicited substantive reply/follow-up from the multiplier list.
- **FAIL:** silence after a real distribution effort. → Do NOT build the labeler.
  Run 5 multiplier interviews first; log findings; redirect.

---

## Phase 3 — Bluesky labeler pilot (target: 4–8 weeks; ONLY after Gate 2 passes)

*The highest-cost, highest-payoff build. It waits behind evidence on purpose.*

- [ ] Stand up AT Protocol labeler service (stackable moderation / Ozone or minimal custom).
- [ ] Weekly pipeline: captures surface top-spreading narratives → pre-trace the head of the
      distribution → phrase-match posts against traced narratives (reuse retrieve-then-confirm
      matcher) → emit label: claim age + trace link.
- [ ] **Silence on the tail.** Sparse coverage is acceptable (Community Notes precedent).
      No label is better than a shaky label — carry the omission-guard philosophy over.
- [ ] Label copy review: structural language only; run banned-vocabulary check on label text.
- [ ] Publish labeler methodology page + corrections path for label disputes
      (link INCIDENT_PROTOCOL).
- [ ] **Bubbles extension (the Spine's convergence sentence), gated hard:** label copy may
      eventually add "this phrasing is diagnostic of narrative N, carried overwhelmingly
      by [cluster]" — ONLY after endogenous clusters exist (Park List: beyond-L/R circles),
      pass the Phase 4 cluster-assignment audit, and survive the banned-vocabulary check;
      membership language stays behavioral ("outlets that co-carried these narratives"),
      never demographic or motive-based. The labeler is the delivery vehicle precisely
      because it detects exposure in situ, on the platform — the only version of "show
      people their bubble" compatible with the no-tracking posture.
- [ ] Optional if capacity: custom feed ("traced narratives this week") as second surface.

**Gate 3 (outward):** opt-in subscribers I don't personally know, retained past week 2.
- **PASS:** nonzero and retained. Scale slowly.
- **FAIL:** investigate before building more — subscriber interviews, label copy tests.

---

## Phase 4 — Validation & legitimacy (parallel slow-burn; start during Phase 2/3)

- [ ] **Measured error rate (overdue debt):** manual audit of ~50 attestations; publish
      precision number + anatomy of failures in METHODOLOGY.md. This is the single most
      citable asset for every audience. (~a few hours of labeling.)
- [ ] **Real recognition test:** circle summaries rated by cross-partisan readers
      ("is this a fair statement of what your side is saying?"). Borrow raters through
      whichever bridging org replied in Phase 2. Target: ≥70% "fair" from members of the
      summarized circle before overlap claims are marketed as validated.
- [ ] **Cluster-assignment audit (prerequisite for any reader-facing bubble claim):**
      false bubble-assignment is the blindspot-claim damage class — an actor placed in a
      cluster they don't belong to, with the site's credibility attached. Before any
      cluster surfaces: hand-verify a sample of memberships against the receipts
      (co-carrying entries, dates, roles); validate the clustering on known ground truth
      (first case: the 2026-10 Talarico burst — the carriers are documented); publish the
      method like everything else. Prerequisite build, small: actor canonicalization
      registry (one outlet, many spellings/domains), without which the graph is confetti.
- [x] **Actor canonicalization registry (built 2026-10-25, after the Oct-26
      densification queues):** canonical actor id → names / domains / handles, resolved
      ~80% mechanically from the corpus's own carrier source_urls (domain as the cheap
      canonical key for outlets), hand-merged aliases for the rest; persons and
      pseudonymous accounts keyed by handle. Consumed by coalitions, the graph, and every
      later cluster stage.
- [x] **Graph v0 — descriptive co-carriage clusters, maintainer-only (built 2026-10-25
      2026, immediately after the registry):** build the bipartite actor↔narrative graph
      from the live corpus (edge = carried/amplified, with role, date, receipt), compute
      descriptive clusters from co-carriage alone. Pure computation, zero API cost,
      NOTHING published. Entrance exam: the clustering must recover the 2026-10 Talarico
      burst (the documented carriers) as a cluster from co-carriage alone — if it cannot
      find a cluster we can see, it has no business claiming ones we cannot. Until the
      cluster-assignment audit above passes, the graph's only consumers are internal:
      Common Ground Report prep and outreach conversations.
- [ ] **Grant applications:** New Pluralists, Hewlett (US democracy program), Knight, RJI,
      Mozilla. By now the evidence pack exists: published report(s), travel data, live
      labeler, error rate. Grants > product path (AllSides CC BY-NC constraint).
- [ ] Revisit AllSides licensing / alternative circle-membership bases if any commercial
      path is ever wanted.

**Gate 4 (outward):** one external institution engages concretely — grant interview,
researcher data request, bridging-org pilot, or educator classroom use.

---

## Standing Disciplines

1. **Gates outward:** after Gate 1, every gate is about other people's behavior.
   Instrument-quality gates are retired — they've been passed enough.
2. **Honesty rule:** low overlap gets reported. Failed gates get logged publicly
   (continue the ROADMAP failure-log tradition in this file's Gate Log).
3. **Capacity rule:** one person with a job. If cadence vs. gates ever conflict,
   **protect the gates, drop the cadence.** Biweekly-that-ships beats weekly-that-breaks.
4. **No new internal phases.** If tempted to insert a Phase 2.5-style audit, it goes in
   the Decision Log with a justification for why it beats the next outward gate.
5. **Localized honesty over blanket disclaimers:** move toward per-claim confidence
   (n corroborating sources / archived / verified) instead of page-level "AI-generated" shrugs.

---

## Gate Log

| Date | Gate | Result | Evidence | Notes |
|---|---|---|---|---|
| 2026-07-09 | 0 | PASS | Thesis rewritten around the loop (README top, INTRO, ABOUT.md); Park List committed; INCIDENT_PROTOCOL.md written; recognition gate defined in METHODOLOGY.md — commits 2db9034, 191ca9b, 7c39888 | Internal gate, trivial by design; the point was forcing the decisions into writing |
| 2026-07-10 | 1 | PASS | Report #1 published with: 19 framing intersections across 15/108 events (3 traced to origins — 2002 / 2009 / 2024-11-25 — with receipts); 3 judge-confirmed cross-circle convergent claims (5 candidates rejected, incl. the highest-similarity one); 49 shared-but-buried stories of 115 both-circle stories in the capture week (receipts vetted; adjacent-coverage row excluded) | Verdict: Tarek, 2026-07-10, after a hostile-reader receipt check — both exhibit articles verified with quoted language; the first-party 2003 trace receipt verified; Le Pen coverage receipts verified (row survives without its one paywalled receipt). His check raised the right question (NBC carries the lead framing as reportage, not championing): under the stricter champion-on-every-side rule 14/19 intersections still stand, so the bar holds under either reading. Caveats: every intersection thin (1–2 outlets/side); stance labels are unaudited AI labels. This was THE LAST INTERNAL GATE — every gate from here is about other people's behavior |
| 2026-12-13 | 2 | FAIL | 8-week window closed under both readings (first cards ~09-18 → Nov 13; first outreach letter 10-06 → Dec 1). Criterion (a): no observed share of any artifact by outside accounts from any cluster — 70-day worker metrics (445 events, crawler-filtered) resolve almost entirely to the maintainer, one friend's October test burst, and known-network friends the maintainer sent the link to (the four Nov visitor traces, reclassified from "organic" on Tarek's correction); the strongest unknown-origin signal is a single Oct-13 DC event request. Criterion (b): two responses to outreach letters — one decline-with-interest, one out-of-scope referral to a bridging org (referral target never replied); zero unsolicited contact; zero follow-ups Nov 9–Dec 13 | Verdict: Tarek, 2026-12-13 ("definitely a fail"). Per the gate's own rule: Phase 3 labeler NOT built; next step = 5 multiplier interviews, findings logged, then redirect. Caveat recorded honestly: the public-share lever (Reddit/Show HN) was deliberately never pulled — gated behind the error audit — so this was a partial distribution effort; the post-audit public share is the gate's second, fuller exercise. Recipient names live in private notes only (2026-10-06 rule); evidence detail in the private gate2-evidence file |
| | 3 | | | |
| | 4 | | | |

## Decision Log

| Date | Decision | Alternatives considered | Reasoning |
|---|---|---|---|
| 2026-07-09 | Adopted loop thesis (provenance + framing overlap), parked omission census & destination-site framing | Upstream-only; downstream-only; status quo | Each half fixes the other's failure mode: provenance prevents false equivalence in overlap claims; overlap prevents tribal weaponization of traces. Evidence base: perception-gap correction is the depolarization intervention with support; pure exposure/mirror interventions are not. |
| 2026-07-09 | Circle membership (1a) is deliberately conservative: foreign-ccTLD domains join a circle via the curated alias file only; name-based matches must be consistent with the domain's own brand label; membership counts dedupe by rated outlet, not actor key | Accept bias_db's fuzzy lookup as-is (coverage_lean's bar) | Corpus audit found nation.com.pk (The Nation, Pakistan) landing in the left circle via brand-label collision, and wire-copy sites (wfmz.com) inheriting AP's identity by display name. A MEMBER_OF edge is a graph fact hostile readers will check — better to miss a membership (honest unrated gap) than to invent one. Same audit fixed 8 drifted alias values that had been silently falling through to fuzzy matching. |
| 2026-07-09 | 1b intersection requires ASSERTION, not carriage: a framing a circle only opposes goes to a separate `contested` list, never the intersection | Count any both-circle carriage (the raw "both" count from circles.py --sweep) | Stance data exists for exactly this. An intersection built on oppose-only carriage would present contestation as agreement — the harmony-propaganda failure mode the honesty rule exists to prevent. Live case: Platner's "Media Bias & Journalistic Malpractice" framing (right champions, left only opposes) correctly lands in contested. |
| 2026-07-09 | Convergent claims keep the two-stage serving discipline: embedding pairs are only CANDIDATES; the label "convergent" requires the stage-2 judge (`--confirm`, batched reuse of matcher's validated Haiku prompt, ~$0.001/event, opt-in) | Label by embedding threshold alone (free, no key needed) | Gate 1 measured embeddings missing blame/consequence distinctions, and 1b validation reproduced it: a not-same pair (snub vs. consulate-opening, 0.81) outranked a genuinely-same pair (Greenlanders' "go home", 0.76). Opt-in because default runs and backfills must stay free (cost constraint) and no key is assumed in the environment. |
| 2026-07-09 | Shared-but-buried coverage evidence = feed carriage OR news-sitemap match at the existing COVERED_THRESHOLD; featuring stays feed-only (position ≤ 5); presence bar ≥2 rated US outlets per side (one_side_only's own bar) | Feed-only coverage — the strict mirror of one_side_only | Feed-only found 0 buried of 21 both-circle stories in the validation week: anything feed-carried by 2+ outlets per side touches some top-5 within a week, so the strict mirror measures nothing. "Covered" should mean "wrote about it" — the sitemap census already provides that under the omission report's standard (49/115 buried once used). Honesty note: the risk direction flips here (a borderline sitemap match could overstate "both circles covered it"), so every sitemap receipt ships the matched article title/URL/similarity and the caveat names the failure mode; Gate 2's audit calibrates the threshold. |
| 2026-07-09 | Recognition rule gains a rider: circle quotes must be in the outlet's OWN VOICE — relayed individual speech never stands as circle voice (METHODOLOGY Principle 4 updated) | Keep the letter-only quote rule | Tarek's review of the Platner intersection caught both representative quotes being relayed speech from individuals whose politics don't match the circle shown (Fetterman's takedown via CNN as the "left" voice; Bill Maher's line via a foxnews.com write-up as the "right" voice). The quote-only rule was satisfied in letter, failed in spirit. Root causes are systematic: the role→stance ladder counts relaying as championing (the expresses/reports construct that failed Gate 2.6b), and quote selection prefers champions. v0 fix is editorial (1c checkbox); a mechanical relay detector (news-typed carrier whose display names a person/show while the URL is an outlet domain) is future instrument work; Phase 4's recognition test is the gate for this class. |
| 2026-07-09 | Beyond-L/R circle expansion acknowledged as an explicit goal and PARKED (new Park List row) rather than worked now | Start an independent/international/endogenous circle immediately | Tarek wants out of the L/R mould, but derailing Phase 1 for it would trade a committed gate for an uncommitted basis: AllSides is the only attributable membership source in hand, and endogenous circles (the preferred path — co-carriage clustering, mission-true, coalitions.py groundwork) need corpus scale and their own validation to survive hostile reading. The 1a schema means expansion is a new CIRCLES row + a new `basis`, not a refactor, so parking costs nothing structurally. |
| 2026-07-10 | Share-card presentation honesty (2a): ages floor ("is 23 years old" at 23.86); circle chips require the quote's URL to sit under the named outlet's own domain; default card set is linked-basis claim-age traces only; "presented as breaking" copy dropped for date-vs-date contrast | Round ages the way issue-02's prose does ("24 years"); chips straight from intersection quotes; cards for every traced fingerprint; keep the plan's sample copy | A floored age is true under hostile reading ("is 23 years old" holds at 23.86; "24" doesn't) — issue-02's "across 24 years" describes an attestation *span*, so the two coexist, but cards are the artifact strangers screenshot and check. A chip naming an outlet whose quote lives on another outlet's domain would repeat the Fetterman/Maher relay trap in miniature (live case: WSJ-editorial-via-Daily-Beast excluded, CBS News stands). embedding_lead attachments are candidates by 1b definition — a candidate can't headline a share artifact. "Presented as breaking" asserts intent we didn't measure; showing first-attested next to in-the-news is the same punch, structurally. |
| 2026-07-10 | Instrument finding (counter-trace pilot): the fingerprint matcher treats a claim and its NEGATION as the same narrative — "vaccines do not cause autism" matched and served the "vaccines cause autism" fingerprint (stopword stripping drops "do not"; signature collision). Workaround: --force. Logged, not yet fixed | Fix the matcher now (negation-aware signatures); ignore | Same lesson as Gate 1's blame/consequence finding in new clothing: negation is identity-critical, surface similarity isn't identity. Risk if unfixed: the request path's match-and-serve could hand a myth's trace to someone asking about the debunk. Not fixed today because matcher changes need their own validation pass (cost/care), and the counter-trace pilot only needed --force; fix belongs with the next matcher work batch. |
| 2026-09-13 | UNPARK the human contribution layer as Phase 2c (community layer: landing focus + contribution flow v1 + provenance-visible visuals). v1 policy: contributions named by default with anonymous allowed (the Wikipedia model); Tarek is sole approver; two contribution kinds first (`add` = earlier attestation, `confirm`/`dispute` = existing elements); no new gate — Gate 2 still closes Phase 2 on distribution evidence | Keep parked until after Gate 2 (the original park condition); open all six ContributionKinds at once; reputation/consensus review from day one | The park condition was "multiplier feedback tells us who would actually contribute" — the friends-first 2b decision supplies exactly that trusted first cohort, so the condition is met in substance a gate early, and outreach gets stronger when "is this fair?" can be followed by "you can fix it — credited." The build is cheap because the layer is dormant, not absent (models.py Contribution/Contributor/Provenance states; viewer badges light up automatically; issue templates as fallback lane). Sole-approver plus the Worker's rate caps keep the honesty rules intact: a human contribution is a claim with receipts, mechanically verified and review-stated, never automatic truth. Earlier-attestation leads because it is the flagship human-finds-what-AI-missed case (live example: the Platner trace's missing pre-July misconduct wave) and dispute/confirm is the cheapest write-back while exercising every badge state (live example: Tarek's Mayo Clinic catch, done by hand 2026-07-10). The Contributor reputation ladder already sketched in models.py stays OFF until contribution volume justifies it. |
| 2026-09-16 | WHO-first presentation quick wins: the trace opener leads with the bolded source (date moves to the parenthesis); the WHO strip is promoted above the spread chart with click-to-highlight names (click a name, that source's dots light up); cards gain a cast deck under the age headline ("Origin: X · amplified by A, B +n") and the cast joins the OG description | Keep the date-led presentation; or jump straight to actor pages | Tarek's direction, echoing his 2026-07-05 "WHO > age" verdict: the mission is determining WHO creates and WHO amplifies, but the visuals had drifted WHEN-first — dates took the stage because role labels kept failing audits, and WHO-as-identity (names, presence, receipts — as robust as any date) was retreated from together with the fragile role layer by mistake. Age keeps the card headline (the Gate-2 share hook of record); the cast gets the deck. Actor pages (the cross-narrative actor surface) deliberately NOT slipped in: a real build whose entity-resolution errors would be misattribution — the most damaging error class — so it gets planned and sequenced against the Gate-2 clock as its own decision. |
| 2026-09-16 (later) | Trace cards go fully WHO-led: the ORIGIN NAME is the headline (eyebrow: 'Origin · <date>'), amplifiers + age + use-count ride the deck; age-led headline remains only as the fallback for traces with no nameable source. Supersedes the age-led card headline of 2a and the 'age keeps the headline' clause of this morning's row | Keep age-led with cast deck (this morning's compromise) | Tarek's explicit call on seeing the cards: 'more interested in the source and spreaders than the age.' Age stays visible (deck + chart label) but the artifact now answers WHO first — consistent with the mission statement and the WHO-first direction. Card set regenerated; og:title now names the source. |
| 2026-09-18 | Usage metrics, privacy-first: the Worker logs page views, search terms, and trace/contribution requests tagged with CDN-derived country/region/city — NEVER IP addresses (IPs only in 48h rate-limit counters); 180-day retention; maintainer-only /metrics endpoint + local metrics.py digest; disclosed in the site footer and METHODOLOGY ("the same standard of measurement we apply to narratives applies to ourselves") | Raw-IP logs; third-party analytics script; no measurement at all | Tarek needs usage/geo evidence (also Gate-2-adjacent: real usage IS other-people behavior), but a trust-focused provenance project storing visitor IPs would undercut its own posture. CF hands geo server-side, so the useful signal costs zero identity storage. Beacons are fire-and-forget and capped per IP so a stuck tab can't burn the KV free tier (~1k writes/day; Analytics Engine is the revisit path at scale). |
| 2026-09-18 (later) | Public trace requests now include the conceptual (idea) lineage: the request path runs `--evidence --conceptual` (~$0.70/request, DAILY_CAP 10 -> ceiling ~$7/day, was ~$0.40/~$4). The three already-served lean traces with idea-older-than-phrasing stories (Iroquois, AI-boys, Platner) upgraded in place via upgrade_conceptual.py — grafts ONLY the conceptual pass onto the published copies, preserving hand corrections | Keep the lean recipe and upgrade selectively on request; or full `--force` regeneration of served traces | Tarek's call after the spot-check discussion: phrasing-only traces understate exactly the traces where the idea is the story (seven-generations: the Haudenosaunee principle is centuries older than any modern phrasing). A phrasing-only answer to "where did this come from" is honest but incomplete. Cost stays bounded by the daily cap; in-place upgrade beats regeneration because the pipeline role-prompt fixes are still queued — a fresh lexical pass could reintroduce the exact errors the spot-check corrected. |
| 2026-09-24 | Contribution flow v2, jumped to the front of the queue on the first friends-round feedback ("the biggest thing: it's very difficult to make additions about origins, amplifiers etc that might differ from what the AI agents are finding" — logged in FEEDBACK_LOG.md). Three changes: `add` is now any-date (mid-history amplifiers, not just earlier-than-earliest); new `edit` kind = structured correction (role/date/attribution/receipt) applied with a dated on-entry note — the same convention maintainer corrections use — plus origin/status/stats recompute; and per-entry "✎ suggest a correction" affordances on every log row and instance detail that prefill the form. Review model unchanged: mechanical checks, sole approver, nothing publishes unreviewed | Keep v1 scope and coach contributors through disputes; or open free-text edits without structure | Feedback names the exact gap v1 deliberately deferred (edit kind). Structured fields keep corrections reviewable and mechanically checkable where free text would not be; the dated-note convention means human corrections are exactly as auditable as maintainer ones. Requires a Worker redeploy (kind whitelist + role field) — flagged to Tarek. |
| 2026-09-25 | The homepage sheds the blanket “AI-generated, not human-reviewed” disclaimer (Tarek's call, with the landing polish): exemplar footers carry scope facts instead (receipts, floor-not-census); the page footer says analyses are AI-generated with per-element provenance/verification labels. Artifact-level honesty is UNCHANGED — per-citation badges, provenance labels, card hedges, METHODOLOGY's one-line statement | Keep the blanket phrase on the homepage; or remove disclosure everywhere | Standing Discipline #5 already replaced the blanket shrug with per-element states where they're load-bearing — the artifacts. Homepage previews link directly to fully labeled pages, so the front-door repetition taxed trust without adding information; and “none are yet human-reviewed” was going stale as human contributions became real. |
| 2026-09-25 (later) | Polarity guard on match-and-serve (pre-distribution, prompted by an external claude.ai review Tarek relayed; the negation collision was our own 2026-07-10 Decision Log row): the same-claim judge is now three-way (same / negation / different) and gates BOTH dedup paths — the lexical signature pre-filter previously served with no judge at all. On “negation” the matched trace still serves (a claim and its denial share one genealogy) but never silently: POLARITY marker → viewer banner (“You asked about the denial…”) + counter-trace offer. Validated against the recorded vaccines collision. Workflow now parses served-match outputs (it previously couldn't — latent). Also shipped: gen_error_audit.py, the pre-registered n=100 attestation precision audit (5 fields + roles separate, Wilson CIs, seeded sample committed in audits/) awaiting Tarek's blind grading | Ship the signature fix (retain negation tokens) immediately too; or route negation matches to fresh generation | The signature fix needs its own validation pass and stays queued; serve-with-banner beats route-to-fresh because the claim's trace is where the history is — the failure was silence, not retrieval. Error rate: labeling hours are necessarily Tarek's (blind), target before wide outreach, not before friends. |

| 2026-10-01 | Scale readiness (2d) adopted ahead of outreach, answering Tarek's existential question ("if I post this to Reddit and it goes viral, the caps make it fail exactly when it matters"). Posture: reading stays free and infinite (static corpus — what actually goes viral is a link to an artifact); the generation budget becomes a VISIBLE, FAIR, eventually SELF-FUNDING economy. Shipped now: match-and-serve ON (hydrate_store.py fills the CI runner's empty store from gallery — the entire two-stage guarded pipeline existed since June but matched against an empty directory in CI, so every duplicate paid full price); queue-not-reject past the daily cap (hourly drain cron; per-IP cap stays hard); serves refund the day counter (the cap buys NOVEL traces only); public /budget endpoint + homepage meter + queued-state UX. Launch posture when sharing publicly: DAILY_CAP=25 (~$17.50/day worst case), PER_IP_CAP=3, console monthly budget backstop ~$150 set first. Payment tiers (sponsor-a-trace, BYO-key) designed and PARKED — see Park List | Keep hard 429s and raise the cap with funding; build payments now; pre-pay a huge corpus up front | A hard "try again tomorrow" at the moment of maximum attention converts a viral spike into mass disappointment; a queue converts it into latency plus a visible, honest story ("today's community budget"), which is Tributary's brand posture anyway. Serves had to stop consuming budget or popular (= heavily duplicated) days would exhaust the cap on requests that cost ~a cent. Payments parked because the free-tier degradation pieces protect week one without payment infra, and demand evidence should shape the mechanism. Deploy order is safe in both directions: the old Worker ignores served:true and 404s /drain harmlessly |
| 2026-10-01 (later) | The polarity judge learns that QUESTIONS address claims: CONFIRM_SYSTEM gains a question rule after the first hydrated-store serve test failed honestly — the lexical prefilter matched "Do vaccines cause autism?" to the published vaccines trace, but the judge rejected the serve as "different speech acts" (a question asserts nothing, strictly). Readers overwhelmingly phrase requests as questions, so every question-form duplicate would miss the cache and pay full generation — a serve-rate killer found by the first real test. Revalidated before shipping: the 30 Gate-1 pairs score IDENTICALLY to the original prompt (4/4 same confirmed, 14/15 different rejected; the single judge error is the same Iran pair, cosine 0.826 — below the 0.85 candidate threshold, so composite false positives stay ZERO), and 6 new question-form cases all pass: question→same, question-about-denial→negation, different-subject question→different, origin question ("where did the claim come from")→same | Normalize questions to declaratives before matching (fragile string surgery); leave it and accept question-form cache misses | The judge was being asked the wrong question: for serving, the relation that matters is between the claims the texts ADDRESS, not their speech acts. Prompt change over query rewriting because the judge sees both texts in context and the rule survives forms rewriting can't anticipate ("where did X come from"). The matcher-changes-need-validation discipline (2026-07-10) was followed: full regression + targeted new cases, one batched Haiku call (~$0.01) |

| 2026-10-01 (prod test) | Same-polarity serve preference, found by the FIRST PRODUCTION SERVE (Tarek's live duplicate test: 81 seconds, $0 generation, budget slot refunded — the chain works): the request "Do vaccines cause autism?" was served the REBUTTAL trace with the negation banner because the negation-blind signature collides a claim with its published rebuttal and the lexical prefilter returned whichever sorted first. Fix: `find_matching_all` returns every colliding candidate (signature hits before n-gram hits); both the lexical path and `match_confirmed` now judge candidates in order (bounded at 3) and a "same" verdict anywhere beats a "negation" on top — the banner only appears when no same-polarity trace exists. Validated live both ways: the question now serves the myth trace banner-free, and "Vaccines do not cause autism." serves the rebuttal trace banner-free — a strict upgrade on the July design (denial requests used to get the myth + banner; now a published rebuttal wins directly). Stub tests cover negation-then-same, all-negation (banner kept), all-different (review), judge-down (nothing serves) | Keep first-hit-wins and accept polarity luck; sort the index so myths come first (fragile, meaningless ordering contract) | The serve target should be decided by polarity, not by filename sort order. Cost bound: at most 2 extra judge calls (~$0.002) on collision, which only happens when a claim and its rebuttal are both published — exactly the case worth spending a cent on |

| 2026-10-06 | The site moves to **tributary.tools** (Tarek's pick; registered at Cloudflare, ~$25/yr at cost, WHOIS-redacted). The path there mattered: tributary.io — his first choice — turned out to be registered and parked for sale on the Atom marketplace (an availability-checking lesson: the RDAP aggregator silently lacks data for ccTLDs like .io/.co/.me, and "no data" read as "available"; gTLD answers were control-tested before the second pass). He explicitly ruled out .news ("not just current events and political information"); .tools codes "open instrument", matching the outreach letter's own language. Same-day full migration: CNAME, og:/twitter: tags, workflow permalinks + deploy-wait, contribute.py permalinks, digest/doc links, Worker CORS (new origins added, github.io kept for transition), all 24 share cards re-rendered (the URL is baked into PNG pixels), site OG card updated by pixel surgery to preserve the hand-drawn glyph. Old URLs 301-redirect; HTTPS enforced same hour; cert verified CN=tributary.tools; Worker reflects the new origin | Stay on tarekelgindy.github.io; buy tributary.io on the aftermarket (four figures); prefixed compromises (usetributary.org) | A personal-username URL reads unprofessional to the org audiences outreach targets, and the username now leaves every visitor-facing URL for ~$25/yr. Timing was deliberate: before outreach and before any viral moment, so emails and card pixels bake the permanent domain. The repo stays under his account (fine — the domain hides it; a transfer later breaks nothing) |

| 2026-10-08 | Quality gates batch (Tarek's call after a friend's playful query produced a noise trace — "Mexican love tacos" drew a 2006 taco-dip recipe as its "first attestation"): (1) **claim-shape gate** — a ~$0.001 Haiku check before any pipeline spend bounces non-claim input (bare keywords, fragments) with a rephrasing hint; judged on shape, never topic/viewpoint; --force bypasses; gate failure never blocks generation; the Worker/site gained a "rejected" state so the requester sees the reason, not a generic failure. (2) **Publication threshold** — a trace whose own layers report nothing reliable (diffuse/unknown + conf <0.4 + no idea lineage) stays reachable at its permalink under a prominent low-confidence banner but is UNLISTED: no corpus row, no search entry, no card (enforced in publish.py, cards.py, and the workflow; predicate mirrored in the viewer). Calibrated over all 19 published traces: exactly one tripped (the tacos trace, now unlisted; its CI-rendered card deleted and de-indexed). (3) METHODOLOGY gains "Publication threshold" and "What we refuse to trace" (private individuals/harassment — public figures stay traceable; written calmly before the first incident, per INCIDENT_PROTOCOL's spirit). (4) **Metrics de-noising within the privacy posture**: view beacons self-filter in-browser for declared automation (UA checked client-side, never stored); metrics.py filters likely-crawler region-days (views-only, homepage-only) by default with --all to include, and --regions gains an aggregate depth signal (distinct paths · searched · requested) — motivated by the certificate-transparency scanner wave that followed the new domain | Delete weak traces outright (requester loses their honest answer); confidence-only threshold (would silently eat honest earliest-found traces — the conjunctive predicate protects them); store session IDs for real bot detection (breaks the no-tracking posture) | Serving and publishing are different acts: the requester is owed the honest weak result loudly labeled; the corpus is the product and is curated by a public, stated rule. Unlisting also removes the main bad-faith incentive (junk never gets an audience with the site's credibility attached). The instrument already knew it was lost (status diffuse, conf 0.35, conceptual refusal) — the failures were presentation and amplification, both now gated. NEEDS TAREK: one worker.js paste (rejected state) |

| 2026-10-11 | The coverage boundary becomes visible (Tarek's call after a claim born on X traced to a bare "0 phrasings" and an over-reaching Marx-1867 idea origin — see CORRECTIONS.md): (1) whenever a trace's phrasing lineage is empty, the viewer now states the boundary plainly — no public-web uses found; Tributary does not index social platforms; the claim may be new, socially born, or both; the idea lineage below traces the TRADITION, not this formulation — plus a contribution prompt, since the reader often holds the social-origin receipt the crawler cannot reach. (2) The instance≠thesis identity gate (a quantitative claim is an instance of a tradition, not the doctrine behind it) joins the role-prompt batch as its third gate, with this trace as the motivating regression case. (3) Social-media indexing timing settled as a posture, not a date: Reddit is public web and gets a targeted search pass when the phrasing lineage comes up empty (cheap, no API integration — the actual reshare in this case was reachable and the lean search budget never looked); Bluesky remains the first true social surface at Phase 3; X/TikTok/Instagram stay parked as API-hostile | Build social ingestion now; leave the bare zero and rely on reader inference; have the maintainer hand-annotate social origins case by case (does not scale — Tarek's explicit point) | An empty phrasing lineage is ambiguous across three very different realities, and the reader cannot tell which without being told the instrument's coverage boundary. Honest incompleteness stated loudly beats silent incompleteness — same principle as the low-confidence banner. The boundary note also converts the blind spot into the contribution layer's flagship case: human adds the hop the machine cannot see |

| 2026-10-11 (role-prompt batch) | The long-queued batch ships, validated: (1) CLAIM POLARITY in the attestation prompts — roles are assigned relative to the TRACED claim; on a rebuttal trace a source debunking the myth is adopting/amplifying the rebuttal, never critic (the Mayo inversion, queued since 2026-07-10) — with an explicit rule that affirmation traces still INCLUDE debunkers as critic entries (the first-documented-pushback milestone depends on them; the first draft of the polarity rule let the model omit them as "belonging to the rebuttal's trace" — caught by the harness). (2) Fiction≠attestation lands in BOTH adversarial passes, whose "an earlier find almost always gets originator" sentence — the literal source of the originator disease — is replaced by coining-evidence discipline accepting internal or external (historiographic) evidence. (3) First-documented≠originator with the oral-tradition rule (Parker case). (4) Instance≠thesis in the conceptual prompts, refined to "claims of the same FORM count as asserting, different numbers/subjects included" after the first wording excluded Piketty-Saez along with Marx. (5) Negation-parity candidate ordering in dedup (same-polarity serves found on the first judge call; judge still rules every serve). (6) Additive schema: framing short_label (denser-visuals unlock) and shared-foundation disagreements_detail with `between` framings; old JSON unaffected. **Validation: validate_prompts.py — a permanent prompt-regression harness replaying the hand-corrected traces' own failure cases as fixtures (HARNESS MODE, no search: the rules are what changed), 5 gate fixtures + 2 originator-preserving controls, best-of-3 per fixture, 7/7 twice consecutively at ship.** Observed and recorded: temperature-0 serving is still nondeterministic, and borderline originator/amplifier calls flip between identical runs — role labels carry sampling variance in production, which the pending error audit grades separately | Ship prompt edits without a harness (the old way — every prior prompt change demanded a bespoke validation pass); full $0.70 regenerations as tests (slow, search-confounded) | The corrected traces are a free answer key, and replaying rules against recorded failures isolates exactly what changed. The harness retires the per-change validation tax permanently: any future prompt edit runs `python validate_prompts.py` for cents. Two controls exist because the first batch draft over-corrected — Kaysing and the 1940 Ministry briefly lost their earned originator labels, which the controls caught |

| 2026-10-12 | Trace vs context becomes structural (Tarek's framing: "a split between a trace of the claim and how it developed, and relevant information that informs context around that claim" — prompted by the Milo and Otis trace opening with Edison 1903): (1) REFERENT BOUND joins the identity gates — for a claim about one PROPER-NAMED referent, asserting requires the same referent and nothing predating the referent can assert; same-form claims about other referents are precedents (related-context, "Precedent:" evidence prefix, never the anchor); descriptive designations ("the poorest billionaire in California") are category slots, not referents, so form-general claims keep the same-form rule — the harness's Marx and Milo fixtures guard the split's two sides, 8/8 twice at ship. (2) The viewer expresses the split structurally: context entries leave the main attestation log and counts, and get a first-class "Tradition & precedents — context, not this claim's lineage" section with an explainer; the five context categories (precedents, doctrine, fiction, documentation-of-older-tradition, deep background) are one product concept — ways to stand near a claim without asserting it. (3) The Milo trace hand-corrected (CORRECTIONS.md): all 21 conceptual entries to precedent, idea lineage honestly empty, the Edison-to-Heaven's-Gate history preserved as the page's most illuminating context | Delete the tradition entries (loses the best material the search found); keep them interleaved with a dimmer style (the exact presentation that made the trace look broken); per-source type rules (context is a RELATION to the claim, not a property of the source — Piketty-Saez is trace for a statistic and would be context for a claim about one named billionaire) | A reader seeing 1903 dots lead a 1986 claim concludes the trace is wrong — honest material presented in the wrong register reads as error. The split keeps both products: the claim's own genealogy owns the origin, timeline, cast, and card; the tradition informs it, visibly labeled as such |

| 2026-10-13 | Opus A/B verdict: **judgment steps stay on Sonnet.** Five known-answer claims per arm, same post-batch prompts, only --judgment-model differing; headline Sonnet 7/11 vs Opus 4/11, corrected to 5/11 after entry-level review (the scorer's keyword net wrongly dinged Opus for correctly labeling the 2025 CDC retraction of "vaccines do not cause autism" as a critic). The texture matters more than the score: Sonnet finds more and earlier (the 1940 Ministry crown, the 1969 moon skeptics, documented-by chains at hedged confidence — matching the product's earliest-found ethos) but drifts from the identity gates under real-search pressure (leaked fiction into the moon log; twice labeled rebuttal-asserting fact-checkers as critics — the exact Mayo inversion the prompt gate's fixture passes 100%). Opus follows the new rules more faithfully (filed Capricorn One/Opération Lune as related-context; zero polarity inversions; 3-5x more precedent/doctrine classifications) but under-crowns evidenced originators, prefers later primary-source anchors, polices the phrasing/idea boundary pedantically (thumbs lexical anchored 2011), and costs ~2x with always-on thinking. Caveats recorded: n=5, one run per arm, ground truth is Sonnet-calibrated (the corpus was Sonnet-generated then hand-corrected). Future experiment parked: Opus on ONLY the adversarial/classification passes, where its rule fidelity showed and Sonnet's leaks live. Collateral yield, permanent: temperature-deprecation handling, thinking-aware output ceilings, the SDK streaming-guard timeout, the canary's wallet probe, and --judgment-model as standing plumbing (next model generation's A/B costs one command) | Flip judgment steps to Opus (~2x cost, no measured origin/role gain); flip everything (worse); skip the experiment and decide by vibes | The accuracy lever was the prompts and identity gates, not the model tier — the A/B confirms the week's work was pointed at the right layer. Real-run gate drift (vs fixture-perfect) is the open quality item, feeding the error audit |

| 2026-10-14 | The referent-bound invariant: a law of physics replaces editorial discipline (Tarek's call after the Kimura trace buried its own found origin under 11 policy/tradition entries and pre-event "early amplifiers": "identifying what is important to include and what should be excluded... I'm worried about it being inherent in how traces are shown"): (1) the conceptual pass now extracts the claim's **referent** — the proper-named thing/event the claim is about, plus the date that thing came into existence — as first-class data; (2) a deterministic, zero-cost post-assembly pass enforces what no prompt gate held under real-search pressure (drift ×5): any asserting entry dated before the referent exists is demoted to related-context with a visible auto-note, and the lineage re-anchors — or, when nothing asserting remains, honestly surrenders its anchor (the Milo shape). (3) Applied to the corpus via apply_referent_bound.py in two stages, both Tarek-approved: explicit referents (claim text) found ZERO violations — machine-validating all five hand-corrections — and the same-day **implicit stage** (claim text names nothing, but the trace's own instances all concern one incident) caught three more: Zendaya (22 cultural-appropriation-canon entries demoted, idea lineage emptied), Israel targeted-killing (4 doctrine entries demoted, idea re-anchored at the 1996 Ayyash killing), and the mayor trace's stale anchor on an all-context record. Every implicit referent hand-reviewed before apply; extractor guesses rejected (traditions like pollice verso and seven-generations deliberately left undated — no datable referent event). Kimura trace itself hand-corrected to the same convention (idea anchor → Kimura 2012, single-origin — the found origin now leads the milestones) | Keep correcting by hand per trace (five corrections prove it doesn't hold); another prompt-rule iteration (the drift is in live search runs that fixtures can't fully reproduce); loosen what enters the log (loses the genuinely illuminating context — the noise was misclassification, not presence) | The temporal half of REFERENT BOUND is checkable arithmetic — nothing can assert a claim about an event before the event exists — so it belongs in code, where judgment cannot drift. Remaining gap, queued: in-pipeline L2 still extracts the referent from claim text only, so descriptively-typed fresh traces need the implicit-referent prompt rule (resolve from found instances; bioweapons + Kimura fixtures ready) before the invariant bites on them without a sweep |

| 2026-10-14 (implicit referent in-pipeline) | The invariant's remaining gap closes (Tarek: "I'd like to see all new traces run like the ones that were fixed"): generation now resolves IMPLICIT referents itself — when L2's text extraction yields no dated referent, one Haiku call (~$0.001) reads the run's own found instances (sampled earliest + most recent, so a precedent-polluted log still shows the current wave) and asks whether they identify one specific incident; the deterministic bound then runs with whatever referent is best. Resolution can never fail generation (exceptions log and skip). The resolver prompt is shared verbatim with the corpus sweep's stage 2 (one source of truth) and carries two safety properties: an explicit EARLY bias (a too-late date erases genuine history; too-early merely misses demotions) and a MECHANICAL cap — the model must name the earliest instance concerning the referent, copied verbatim from the digest, and the bound never exceeds it (built after a live near-miss on the Trump-crypto trace, which the upgraded sweep then genuinely corrected: 1777 idea anchor → 2025, see CORRECTIONS). Validated: 5 new harness fixtures (bioweapons polluted-log, Kimura report-vs-incident dating, Trump cap, statistic + perennial must-stay-silent controls), full harness 14/14 twice consecutively; integration test proves the exact pre-fix bioweapons shape self-corrects end-to-end in-pipeline | Prompt-only rule in CONCEPTUAL_SYSTEM (L2 sees the claim before the lineages exist, and prompt rules are what drifted five times); loosening the L2 proper-named referent rule to cover definite descriptions (would re-litigate a validated prompt; the instances-based resolver has strictly more evidence); Sonnet for the resolver (Haiku passed all fixtures; escalate only if live runs wobble) | Division of labor: the strict text rule keeps L2 conservative, the instances resolver catches what text alone cannot, and the deterministic pass holds the invariant — judgment is confined to one small, fixtured, capped question. Every new trace now runs under the same referent discipline the corrected traces were held to |

| 2026-10-15 | Empty-lineage social rescue ships — and falsifies its own premise honestly: the 2026-10-11 decision assumed "Reddit is public web, targeted search pass, no API integration." Measured today: the web_search index carries essentially NO reddit content (seven site:reddit.com queries on a story that saturates r/todayilearned → zero reddit results; the model's queries were correct), and reddit's own endpoints refuse honest non-browser clients (www: 403 even with a browser UA; old.reddit: 200 but an interstitial page). So the rescue pass — fires ONLY when the phrasing search finds nothing, i.e. exactly on the socially-born blind spot — leans on what measurably works: quoted-phrase retries, t.me/s receipts, cited-social-origins via reconstruction journalism, one archive attempt; reddit demoted to one attempt + the cited_via route. Real reddit coverage moves to Phase 3 (OAuth API, beside Bluesky). Shipped with it: (a) a SELF-CITATION guard in every search prompt — tributary.tools is the instrument's own output, never an attestation (preventive: the corpus is becoming search-indexed); (b) a free deterministic test suite (tests/, 14 tests: the invariant's demote/re-anchor/surrender branches in both object and dict form, the resolver's too-late cap incl. the hallucinated-cap case, digest sampling, weak-trace BOTH sides per the cards-guard lesson) running on every push via tests.yml — no API key, model-judgment fixtures stay maintainer-run; (c) harness fixture for the rescue prompt (t.me accepted + event-only excluded + self-cite excluded), 15/15 at ship | Reddit via OAuth API now (real integration cost + credentials in CI, for one surface, before Gate 2 says the product earns it); scraping reddit with a spoofed browser UA (circumvention is not this project's posture); shipping the rescue without measuring whether site: queries work (would have shipped a dead code path labeled as coverage) | A capability the index cannot serve must not be advertised as coverage — better a pass that does what it measurably can, plus a recorded limit. Side finding, logged for the audit: a fresh lean run of the wealth-statistic claim now finds 10 phrasing instances (earliest 2025-10-23) where the 2026-10-11 run found zero — search recall varies run to run, so "0 phrasings" traces may be improvable on re-run; the published trace was left untouched pending a deliberate regenerate-and-republish decision |

| 2026-10-15 (referent display) | The referent becomes reader-visible (Tarek: "I also like the idea of showing a trace's referent"): a quiet metadata line under the claim phrase — "About one specific thing: <referent> — dating from <date>. Nothing older can assert this claim; such material appears under Related context." (description-only form for undated referents like oral traditions); the Related context explainer gains a referent-aware closing sentence stating the invariant in reader language. Renders only when a referent is stored (10 live traces today); form-general traces are untouched. Verified: inline-script syntax via node --check, the insertion logic against all three referent shapes | A warning-style banner (the referent is the filing rule explained, not a caveat); showing it only on traces with demotions (readers of clean referent-specific traces benefit equally) | The invariant's filing decisions were previously explained only inside per-entry auto-notes; the page should state its own organizing rule where every reader starts |

| 2026-10-18 | The Talarico calibration's mechanical batch (Tarek ran a known-answer test on a live disinformation case — a claim about a named candidate born in a coordinated X burst — then supplied ground truth incl. a reconstruction article and the originating post; the blind run's misses each became a judgment-free guard): (1) **snowflake dating** — an X status id encodes its creation timestamp, so any instance whose source_url is an X status link gets its date set by arithmetic, and a link whose id cannot decode is a model-invented placeholder, flagged with confidence capped (the blind run fabricated exactly one); (2) **one crown per lineage** — at most one evidenced originator, earliest-dated wins (a later coiner cannot coin what exists), ties break on confidence; the blind run crowned three near-simultaneous amplifiers; (3) **deny-forms join the examiner-title regex** — denial coverage sat as mass-amplifier at 0.95 while the trace showed zero critics; the replay of all three passes over the stored blind trace yields exactly the ground-truth shape (one crown, 2 placeholder/date fixes, critics 0→8); (4) **the parallel-emergence line** in the viewer — when the pipeline itself found polygenesis, the page states the observable ("N distinct carriers within D days of the earliest documented appearance") with an explicit boundary sentence: simultaneity is the observable; the instrument never infers intent or coordination — that is reporting's job (the Guardian's reconstruction did it by phone calls, not timestamps). Tests 22/22 (suite grew by 8); calibration trace stays UNPUBLISHED by Tarek's call — its value was the calibration | Infer coordination from burst patterns (defamation-adjacent machine verdicts about named people — the exact inverse of the project's posture); hand-correct the Talarico trace (Tarek: fixing the case isn't the goal); direct X ingestion (API-hostile; the cited-social-origins + snowflake route already dates and attributes documented posts without it) | A known-answer run against a professionally reconstructed event is the cheapest full-pipeline audit available, and each class of miss earned a code-level guard rather than a prompt plea — the referent-bound pattern repeating. Attribution division of labor made explicit: Tributary builds the checkable timeline skeleton; journalists attribute responsibility on top of it |

| 2026-10-18 (policy removal) | First live execution of "What we refuse to trace": a visitor-requested trace about the online unmasking of a sexual-assault complainant was REMOVED within the hour of discovery (trace + card + all indexes; live 404 verified; CORRECTIONS row omits the name permanently). The trace republished the alleged identity in quote fields — in a case whose own log records that the crowd had likely named the wrong person. Queued as the structural fix: a dedicated private-individual/doxxing refusal gate at intake (one Haiku question alongside the shape gate: is this claim about a private individual's identity, or is its evident purpose assembling information about a person? — refusal shown to the requester as a policy decision with the METHODOLOGY link). NEEDS TAREK: whether to rewrite git history to purge the name from the two commits that carry it (force-push; recommended — victim privacy outweighs history hygiene on a solo repo) | Leave it live because the mechanics were sound (a well-made trace of a doxxing is an index OF the doxxing); add topic judgment to the shape gate (shape-blindness is deliberate and protects viewpoint neutrality — the refusal belongs in its own named policy gate, so refusals are legible as policy, never as hidden topic filtering) | The policy was written calmly in advance precisely so this decision would take minutes, not a debate. It did |

| 2026-10-18 (policy gate ships) | The refuse-to-trace policy becomes enforceable at intake, hours after its first live execution (Tarek's framing accepted: the removed trace's SKELETON — who leaked, who amplified, who resisted — was legitimate accountability material; the payload was the violation, and even a redacted trace is a one-click index to the identity via its own receipt links): (1) METHODOLOGY's "What we refuse to trace" gains the identity-revelation refinement — the revelation is never traceable (receipts ARE the harm for this class); the campaign around it is traceable in principle under a strict payload rule that cannot yet be guaranteed mechanically, so such requests refuse at intake with the distinction explained; (2) `_policy_gate` — one Haiku question, deliberately SEPARATE from the topic-blind shape gate so refusals are legible as named policy, never hidden topic filtering; runs after shape passes in both lanes; fails open; --force = maintainer lane; refusals reuse the rejected-state plumbing (budget refund included) and offer a would-trace alternative; (3) workflow reason-extraction extended to the policy-refusal format; (4) harness: refuse fixture (the Cornell request) + two must-not-refuse controls (Talarico public-figure, general health claim) — 18/18; end-to-end CLI proof: the original offending request now refuses before any spend in both lanes | Fold the policy into the shape gate (breaks the shape gate's deliberate viewpoint-neutrality posture); build the payload-rule constrained-trace mode now (fragile: one regenerate or contribution re-imports the identity; revisit with editorial capacity post-Gate 2); leave enforcement manual (the incident proved visitor traffic reaches policy cases faster than review does) | The gate's scope is narrow by prompt: public figures stay traceable no matter how uncomfortable, pseudonymous actors' public acts stay traceable, lean-traceable when unsure — refusal is for clear private-individual cases, and every refusal names its policy to the requester |

| 2026-10-19 (campaign-form trace published) | The policy's second half becomes a living artifact (Tarek reviewed and approved): the Cornell doxxing CAMPAIGN published as trace 8b00d0c0e061 — "an online campaign sought to unmask the Cornell Seven rape case's Jane Doe" — with the payload rule enforced and visible: 5 text redactions, 8 links withheld with per-entry reasons (6 payload-verified by fetching every source, 2 fail-closed unverifiable), public actors still named, pre-campaign coverage and doxxing-history scholarship filed as Related context, both lineages anchored at the campaign's documented 2026-09-29 start. The original phrasing stays in variants, so a visitor asking about the revelation gets SERVED the accountability story (match-and-serve) while fresh generation stays refused (policy gate). Absence check green on every published artifact, from a term file that never enters the repo. The trace preserves the campaign's most damning fact without repeating its harm: the published name identified a wrongly doxxed, uninvolved woman | Publish the pipeline's raw output (removed 10-18 for exactly that); keep refusing entirely (loses the accountability story and the demonstration that refusal ≠ topic-dodging) | WATCH ITEM (Tarek's call): this topic is a candidate flashpoint for "Tributary enables doxxing" framing if usage spreads — not a problem at current scale, but INCIDENT_PROTOCOL applies if it ignites, and the redaction-locked trace + the policy gate + this log row are the prepared answer. Contributions touching 8b00d0c0e061 require maintainer review with the absence check before merge |

| 2026-10-19 (upstream quality queue — tabled) | Tarek's call: the upstream-trace issue inventory is tabled as TODOs targeted for ~the week of 2026-10-26, in recommended order: (1) **guard sweep** over the pre-guard corpus (snowflake dates / one-crown / deny-as-critic, apply_referent_bound-style dry-run→review→apply; a double crown already caught by accident on the saturated-fat trace); (2) **trace update pass** for staleness — breaking-claim traces freeze at generation; rerun just the recent-window search and append post-anchor instances, never touching settled history; (3) **proactive receipt archiving** at generation (submit cited URLs to archive.org/archive.today, store archive_url — the writing half of the existing Wayback fallback); (4) **empty-lineage retry** with quoted n-grams before concluding 0 phrasings (the wealth-stat recall-luck case); (5) **date-precision debt** (~137 legacy year-only dates rendered as exact days); (6) **foreign-language license for the archaeology path** (conceptual-ancestors gets the recent-origin pass's cross-language rule + fixture); (7) **verify contribution-flow review** is maintainer-gated everywhere (quality + payload surface). Critic-gap sizing and any heavier stance-check wait on the blind audit, which remains the ranking function for 3/4 of this list | Build now (momentum is real but the week already shipped the policy arc; the audit should rank the interpretive items first); drop (each is a measured or recorded gap) | Tabled, not parked: these are committed next-step items with evidence behind them, distinct from the parked speculative set (Opus-adversarial arm, SDK 1.x, Phase-3 social) |

| 2026-10-19 (downstream queue — tabled; the bubbles goal named) | Downstream analysis tabled as TODOs beside the upstream queue (~week of 2026-10-26+): (1) **weekly freshness loop** — agenda layer's daily prominence capture → top-N events → batch analysis (half-price) → publish; feeds a serialized Common Ground Report (corpus today: 105/112 events created in June, zero since September — a museum, fatal for the journalist audience); (2) **framing↔trace auto-join** at publish via the existing matcher (today 4/112 events link any framing to a trace — the two products barely meet); (3) **event_date from receipts** — derive/bound the headline date from carrier dates (the Odeh rule as code; 104/112 events have an empty event_date) + "coverage as of" display; (4) **downstream quality floor** (is_weak_trace analog) + framing dedupe/count honesty (the June batch's uniform 8-framings pattern suggests quota-filling) — preceded by a small blind audit sample of framings/carrier labels (downstream never had its 2.8 moment); (5) **lean for the real audience** — prefer deriving lean from own-carrier cross-trace behavior over US-centric AllSides (55% abstention today); (6) shared debt: receipt archiving + surfacing the 37% unverified-carrier rate. Tarek also named the connecting goal: understand the narratives that form around events and the NARRATIVE BUBBLES — who is in them, who pushes which agendas — and, much later, show people the bubble a phrasing belongs to when they meet it. This is the bipartite actor↔narrative graph + circles work by its real name; recorded as the integration north star with its guardrails (membership from observed carrying behavior only; "pushes" stays a structural observation — repeated early-amplifier position — never a motive claim; reader-facing delivery via the Phase 3 labeler so no user is ever tracked; cluster claims get audit discipline before any reader sees them, false bubble-assignment being the blindspot-claim error class) | Build the graph now (30 traces + 112 stale events is too sparse for honest clusters — densify first via items 1–2); frame bubbles as L/R (the narrative-centric stance is the product's differentiator); diagnose readers ("you are in bubble X" invites identity defense; show the map with the unshown parts instead) | The staged path: actor canonicalization registry → descriptive co-carrying clusters on the densified corpus → per-trace "who carries this" surfaces → labeler delivers "this phrasing belongs to narrative N" in situ. Validation ground truth #1 already exists: the Talarico burst cluster |

| 2026-10-19 (bubbles roadmap dated) | Tarek approved the sequenced path to the Spine's convergence goal, now dated in Phase 4: his audit + outreach follow-ups (now→Oct 22) → the tabled densification queues (week of Oct 26: guard sweep, framing↔trace join, weekly downstream loop first — the join and loop compound weekly) → actor canonicalization registry + graph v0 with the Talarico entrance exam (early Nov, maintainer-only, zero API cost) → Gate 2 verdict (~early Dec) picks the delivery stage (pass → Phase 3 labeler ships claim-age labels first, clusters stay internal until the Phase 4 cluster audit; fail → interviews per plan, graph keeps internal value). Explicitly NOT doing before the gates: cluster-facing UI, published membership claims, labeler work | Skip ahead to clusters on today's corpus (~31 traces + stale events = anecdotes, not clusters; early wrong membership claims are the blindspot damage class in public); treat the share decision as separate from this roadmap (it isn't — visitor traffic is corpus densification) | The fastest route to the goal is not skipping the checkpoints in front of it |

| 2026-10-19 (2e build plan) | The tabled queues + graph prerequisites become section 2e — four dependency-ordered batches, Oct 26–Nov 7: A receipts & rigor (embed-recovery first so the guard sweep runs it; sweep, quoted retry, foreign-language license, precision backfill, contribution-flow audit), B downstream revival (event_date from receipts, framing↔trace join = the graph's edge supply, minimal quality floor BEFORE anything publishes unattended), C the compounding loops (weekly downstream loop N=3 with Tarek reviewing the first two weeks, trace update pass, receipt archiving, carrier-honesty badge), D graph groundwork (registry, graph v0, Talarico exam). Costs: ~$10–15 one-time, ~$3/week ongoing. Maintainer checkpoints at: sweep apply, first loop publishes, alias merges, the entrance exam | One mega-batch (review checkpoints vanish inside it); value-first ordering ignoring dependencies (the loop before the floor publishes junk unattended; the sweep before embed-recovery leaves placeholders it could have fixed) | Lettered-subsection precedent (2c, 2d): a build plan is not a phase and adds no gate; the gates it serves are unchanged |

| 2026-10-19 (Batch A shipped same-day — Tarek: no reason to wait) | All six receipts-and-rigor items live: (1) embed-recovery pass in-pipeline + in the sweep (sole-embed recovers, multi-embed disambiguates by snowflake date, ambiguity refuses); (2) guard sweep over the corpus — dry-run reviewed, then applied: 9 surplus crowns demoted across 7 traces (every demotion verified against a genuinely earlier crown: moon 1969 NYT keeps over 1970; flat-earth 1819 Anti-Newtonian over Rowbotham 1849; nuclear 1946 over WASH-740; climate-grid 1987; marginal-emissions 1990; Israel 2002; vaccines-rebuttal 1998-era), ~23 year-precision marks, zero placeholders found (corpus was already clean), cards re-rendered (ages unchanged — crowns moved, anchors didn't); (3) quoted-n-gram retry before the social rescue; (4) foreign-language license in both archaeology prompts + a Russian-candidate harness fixture; (5) conservative date-precision backfill; (6) contribution-flow audited: maintainer-gated end-to-end (intake → pending issue → approve label → apply), now with a redaction-lock warning injected into review issues targeting redacted traces. **And one honest revert:** the deny-forms left the examiner-title regex the day after they entered it — the sweep's own dry run produced the counterexample (on "Platner ACCUSED of assault", "Platner denies allegations" coverage confirms the accusation; stance depends on claim shape, which a title regex cannot know); the sweep also gained a rebuttal-polarity skip so the remaining function-word regex never re-breaks the hand-corrected Mayo-class entries. Tests 26/26; harness 19/19 twice | Keep deny-forms with more regex epicycles (stance is not a title property); apply the sweep without per-entry review (the deny counterexample was CAUGHT by that review) | A guard that survives one day but leaves behind a counterexample, a test documenting the revert, and a sweep guard is a cheap education. Denial-coverage labeling now waits on the audit, where it always belonged |

| 2026-10-25 (Batch B shipped) | Downstream revival core, with two self-caught rule corrections en route: (1) **event dates from receipts** — all 112 events now dated (104 were empty) and stamped coverage_as_of, with the bounding rule weakened to its PROVABLE half after the dry run nearly "corrected" the true date of the 2024 Iran strike on a retrospective analysis: coverage cannot precede its event (dates after latest coverage fall back to earliest coverage) but old-dates-with-late-coverage are legitimate and only FLAGGED (2 flagged for eyeball review; year-precision stored dates pad rather than fall back); (2) **framing↔trace joins live** — similarity distribution measured first (max 0.683 against serve thresholds of 0.85: serve calibration is the wrong band for joins), then a 0.55 join band with the Haiku judge required: 25 candidates judged, 3 confirmed same-claim joins (both Arctic-consulate framings → the Arctic trace; the Odeh framing → the targeted-killing trace born from that very event), 1 negation correctly withheld, the viewer's dead-end "(origin trace exists, not included here)" branch now a real link to the published trace; (3) **event quality floor** — is_weak_event (<2 framings, or checked-carriers-all-failed), corrected on its own first dry run after it unlisted 28 June events whose carriers were merely UNCHECKED: never-checked is unknown, not bad; the unchecked backlog verifies in the Batch C archiving crawl. Tests 28/28 | Trust the 45-day coverage window for all events (retrospective analyses falsify it); join on embedding similarity alone (the judge rejected 22 of 25 — relatedness is not sameness); keep the floor's zero-verified rule (it punished legacy data for a check that never ran) | Three for three: every mechanical rule in this batch was wrong on first draft and caught by its own dry-run review before touching published data — the dry-run→review→apply discipline is now empirically the project's cheapest error filter |

| 2026-10-25 (Batch C shipped) | The compounding loops, with the first batch already produced for review: (1) **weekly downstream loop** — weekly_events.py selects the week's top broadly-carried agenda stories (clustered over 7 days, ranked by distinct outlets, difflib-deduped against published events), and weekly-events.yml (Mondays 05:00 UTC + manual dispatch) feeds up to 3 through the SAME gated event lane visitor requests use, then floor → cards → joins → race-retry push → a digest issue for the maintainer checkpoint. The first batch ran locally: picks were France-riots (gate BOUNCED it as unanchored — the shape gate refereeing the loop exactly as designed, cost $0.001), Musk/Starlink (8c5dad4938b0), Putin-talks (cc35d43a64e1), and Israeli-election (2503f4cdf5e5) — all three passed the floor, carded, and are Tarek's ✋ first-week review set; (2) **update_trace.py** — append-only freshness: re-runs only the phrasing search, appends post-anchor novel-URL instances through the deterministic guards, NEVER edits settled history, never lets an appended instance take a crown, and prints (without applying) anything claiming to predate the anchor — re-anchoring is a human call; (3) **archive_receipts.py** — one resumable rate-limited crawl doing both halves of receipt durability: HTTP-verify the never-checked June carriers (the floor's food) and Wayback-archive receipts (availability lookup first, SavePageNow for anchors/crowns, capped per run); first slice running; (4) **carrier-honesty badge** — event pages state verified/checked/unchecked counts, never conflating unknown with bad | An LLM-judged story picker (the agenda layer's countable prominence is already the neutral signal); letting the loop re-run or edit existing events (append-only new events only); archiving via archive.today (no API, flaky — Wayback's save endpoint suffices) | The loop is the first thing that publishes on a schedule rather than per-request, which is why every safeguard it passes through (shape gate, policy gate, floor, race-retry, digest issue) already existed and was battle-tested on the request path first |

| 2026-10-25 (Batch D shipped — 2e complete) | The graph substrate exists and the entrance exam spoke: (1) **actors_registry.py** — 1084 canonical actors (1053 outlets, 31 accounts) resolved mechanically from the corpus's own URLs (registrable domain for outlets; substack-class subdomains and x/t.me/bsky handles ARE the actor; platform pages are nobody); 30 merge candidates await the maintainer ✋ (registry/actors.json `merges` map consumes approvals); the registry file is public — it only groups names the corpus already publishes; (2) **graph.py v0** — 928 carriage edges (28 through the Batch B joins), critics excluded from co-carriage by principle (a bubble is who PUSHES; folding debunkers in would merge every fact-checker into the bubbles they cover), union-find clusters over shared-narrative pairs, output REFUSES to write inside the repo; (3) **the Talarico entrance exam, measured**: 4 of 8 documented burst actors carry anything else in the corpus at all; at meaningful thresholds the burst does not bind; at min_shared=1 everything fuses into a 386-actor blob glued by mega-carriers (wikipedia/aljazeera/npr carry everything, bind nothing) — the pre-registered "not dense enough yet" outcome, now with numbers: the density target is burst actors sharing ≥2 narratives, which the weekly loop feeds every Monday. Where density already exists the method finds REAL structure unprompted: a 4-actor medical-explainer cluster (AAP, Cleveland Clinic, Healthline, Snopes) bound by the two gum narratives — the first bubble Tributary ever observed, and it's doctors | Tune community detection until the burst "recovers" (overfitting to the answer key — the exam exists to measure density, not to be gamed); count critics as co-carriage (merges fact-checkers into their subjects); publish anything cluster-shaped (Phase 4 audit gates it) | Graph v1's requirement is now named by its own data: promiscuity weighting (an outlet carrying 30 narratives binds nothing; two actors sharing two NICHE narratives is signal) — built only after the cluster audit defines right. 2e stands complete: A+B+C+D in six days against a planned two weeks |

| 2026-10-27 (URL-date pass) | The non-X sibling of the snowflake pass, built from the day's live failure and its own dry run's false positives: news URLs carry the publisher's date path, and the pass corrects ASYMMETRICALLY — stored-later-than-path always corrects (a page cannot postdate itself; caught a '2026' entry that is a 2017 Carnegie piece, which then cascaded correctly: re-dated → demoted to precedent by the referent sweep → Trump idea anchor restored to 2025); stored-earlier corrects only within 2 years (the CNN 2019→2020 typo class and month fills); stored-earlier-by-more is the documented-via convention (an 1818 pamphlet linked via its 2017 documenting article) and is never touched; upload/download/assets paths are hosting dates and get no opinion. First dry run proposed 39 corrections of which ~half were those two false-positive classes — per-entry review caught them before apply, again; the refined pass applied 20 genuine corrections corpus-wide, all reviewed. In-pipeline for every future trace, in the sanity sweep for the corpus, 33/33 tests | Correct symmetrically (bulldozes documented-via dating and the IPCC-report-under-uploads/2018 class); trust the first dry run (the review step has now caught first-draft rule errors six times in nine days) | Receipts by arithmetic, fourth instance: snowflake ids, embedded tweets, carrier-date bounds, now URL date paths — every date an adversary or a model can get wrong, cross-checked against something neither controls |
| 2026-11-09 (interim audit review, n=15) | Tarek's call at 15/100 graded entries: his notes carry the insight, so they become fixes now while the boxes wait for n=100. Acted only where nothing being graded is touched: role x relation demotion is DETERMINISTIC in _role_sanity_pass (related-context never wears an amplifier badge; critic survives — audit items 1/12), the adoption bar (publishing != adopting, item 9) and the cited_via consistency rule (items 6/8/14) are prompt text in both layer prompts, and the viewer shows a 'context' badge + via-chips in log rows (reference-host fallback revived: the parser writes cited_via="" on every entry, which had silenced the heuristic). Every corpus sweep deferred until grading closes; criteria stay frozen per the file's own pre-registration; no interim rate | Wait for all 100 gradings before acting; sweep the corpus immediately | Sampled rows are self-contained quotes of the September snapshot, so display/pipeline changes cannot contaminate later gradings. Harness replay was honest about mechanism: both new fixtures PASS against the old prompts in harness mode — the live failures were retrieval-context drift, not a rule gap — so the deterministic pass is the binding guard and prompt text is reinforcement. 35/35 tests; both fixtures pass de-biased |

## Feedback Log

*(Verbatim replies from multipliers, labeler subscribers, hostile readers. Date, who, quote, action taken.)*
