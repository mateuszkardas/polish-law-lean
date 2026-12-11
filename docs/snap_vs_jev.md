# Snap 1.3 vs Jev on the tasks where this project used Jev (11 December 2026)

Translated from the Polish original (`docs/research/snap_vs_jev.md` in the working repo). Legal terms: an
*authorisation* (upoważnienie) is a statutory provision that tells an authority to issue a regulation; a
*regulation* (rozporządzenie) is the secondary act issued under it.

## Verdict

On identical states and identical questions, Snap (SubQ Snap 1.3) is at least as good as Jev (`jev-latest`), and
clearly better on the harder cases. In D1c (does this provision authorise this regulation?), on the easy test
with randomly mixed pairs, both models reach AUC 0.998–1.000. On hard negatives (a different authorisation from
the same statute) Snap has AUC 0.988 against 0.971 for Jev. At the 0.3 threshold the project uses, Snap catches
92% of the bad pairs and Jev 75%. In D5 (kind of authorisation) Snap classifies 40 of 46 labelled items
correctly and Jev 34 of 46. The Snap variant with the full text of the statute in the state gets 42 of 46 and
separates confirmed gaps from conditional and spent authorisations without error (AUC 1.000). Before, that took
a manual reading of the transitional provisions. On the 876 production D1c pairs, however, Snap is stricter: it
flagged 36 pairs against 11 for Jev. 28 of its extra flags are regulations with several legal bases (none of
which alone covers the whole title), which in practice is noise. Jev is 2–5 times faster per request (median
0.17 s against 0.4–0.9 s). On the same text it uses about 1.65 times more tokens, at almost the same list price.
All data are below. The labelled sets are small (D5: 46 items), so the D5 differences are a hint, not proof.

Cost of the study: Jev $0.0215 (about 511k tokens, 5 entries in `data/spend.jsonl`). Snap: 1,666 calls and
6.26M tokens, $0 during the launch promotion. Errors and 429 responses: 0 for both models. Snap concurrency: 2
(`d6_snap_triage.py` was running in parallel).

Scripts and raw results: `results/snap_vs_jev/` (`prep.py`, `common.py`, `run_d1.py`, `run_d5.py`,
`run_d1prod.py`, `analyze.py`, `sets/`, `raw/`). `sets/d5_fulltext.json` (16 MB, full statute texts) is not in
git; `prep.py` rebuilds it.

## Method (shared)

- The same states and the same wording of questions, taken from the code: `Q` in `tools/d1_semantic.py` and `Q`
  in `tools/d5_triage.py`. Snap gets exactly the same JSON (`state`, `questions`) as Jev. One question per
  request, as in the original.
- Snap variants (reported separately):
  - **snapbatch** (D1): 40 pairs in one state (`pairs`) and 40 questions `auth_i`. Each has the original
    wording preceded by "Consider only the entry with i=k…".
  - **snapfull** (D5): one request per statute. The state holds the full text of the statute (`act_text`, with
    unit addresses in brackets) and all its D5 items; the question `kind_i` has the original options. One added
    sentence: use `act_text` to check transitional provisions, deadlines, expiry and conditions. Three statutes
    exceeded 800k characters (Aviation Law, Renewable Energy Act, Water Law) and were cut to a window around
    the first item of that statute.
- Labels come only from existing sources (described with each task). No new judgements were added.
- AUC with a 95% bootstrap interval (1,000 resamples). Latency is the client-side time of one HTTP request.

## Task 1: D1c, does the provision authorise this regulation (`tools/d1_semantic.py`)

**Question (noul `auth`):** does `provision` by itself authorise the authority to issue a regulation whose
subject matter covers the subject in `regulation_title`. Low P marks a candidate for "basis renumbered, or ISAP
points to the wrong unit". The project used the threshold P < 0.3 (input to `m1_preamble.py`).

**Sets:**

| set | n (pos./neg.) | label source |
|---|---|---|
| calib | 40/40 | exact replay of the `calibrate` mode (seed 7: true pairs and pairs with a provision from another statute). Note: `d1.jsonl` has 10,111 live pairs today and had 876 on 10 December, so the sample is not the same as then |
| big | 150/150 | same construction, seed 11 |
| hard | 100/100 | true pair vs a different authorisation ("by way of regulation…") **from the same statute**, from another article, not cited by that regulation |
| m1silver | 13/13 | `data/flags/m1.jsonl`, `isap_differs` rows from 2000 on, class `differs`. Positive = the unit from the preamble (the binding text in Dziennik Ustaw); negative = the other unit given by ISAP |

The "positive" label in calib, big and hard is the pair from ISAP metadata, not a hand-checked pair, so some
positives may be wrong (example below). Negatives in hard are built mechanically and may include a few
topically related provisions. The project has no manual verdicts for D1c pairs: `results/d1_triage.md` is about
the "all legal bases dead" claim, not about the Jev question.

**Results.** "Flag" means P < threshold. Prec. is the share of bad pairs among the flags; rec. is the share of
bad pairs that were flagged.

| set | model | AUC [95% CI] | mean P pos. / neg. | threshold 0.5: prec. / rec. | threshold 0.3: prec. / rec. | errors | latency median / p90 [s] | tokens / item |
|---|---|---|---|---|---|---|---|---|
| calib | Jev | 0.999 [0.996–1] | 0.89 / 0.04 | 0.98 / 1.00 | 0.97 / 0.97 | 0 | 0.17 / 0.20 | 724 |
| calib | Snap | 0.999 [0.996–1] | 0.97 / 0.00 | 0.98 / 1.00 | 0.98 / 1.00 | 0 | 0.71 / 0.94 | 435 |
| calib | snapbatch | 0.999 [0.996–1] | 0.96 / 0.02 | 0.98 / 1.00 | 0.97 / 0.97 | 0 | 9.9 per 40 items | 422 |
| big | Jev | 0.998 [0.996–1] | 0.89 / 0.04 | 0.98 / 1.00 | 0.99 / 0.99 | 0 | 0.17 / 0.19 | 727 |
| big | Snap | 1.000 [0.999–1] | 0.97 / 0.00 | 0.97 / 1.00 | 0.97 / 1.00 | 0 | 0.94 / 1.32 | 439 |
| big | snapbatch | 0.998 [0.995–1] | 0.97 / 0.02 | 0.99 / 0.99 | 0.99 / 0.98 | 0 | 7.8 per 40 items | 425 |
| **hard** | Jev | 0.971 [0.949–0.988] | 0.89 / 0.22 | 0.98 / 0.84 | 0.99 / **0.75** | 0 | 0.17 / 0.19 | 744 |
| **hard** | Snap | **0.988** [0.970–0.999] | 0.95 / 0.07 | 0.95 / 0.93 | 0.97 / **0.92** | 0 | 0.39 / 0.78 | 452 |
| **hard** | snapbatch | 0.976 [0.952–0.994] | 0.94 / 0.15 | 0.97 / 0.88 | 0.98 / 0.84 | 0 | 8.1 per 40 items | 439 |
| m1silver | Jev | 0.994 [0.964–1] | 0.85 / 0.05 | 0.93 / 1.00 | 0.93 / 1.00 | 0 | 0.17 / 0.19 | 732 |
| m1silver | Snap | 1.000 | 0.92 / 0.00 | 0.93 / 1.00 | 0.93 / 1.00 | 0 | 0.38 / 0.46 | 446 |
| m1silver | snapbatch | 0.994 [0.964–1] | 0.90 / 0.05 | 0.92 / 0.92 | 0.92 / 0.92 | 0 | 4.4 per 26 items | 434 |

**Production (876 pairs from `data/flags/d1c_jev.jsonl`, unlabelled).** Snap got the same states as Jev on
10 December.

- Agreement of decisions at threshold 0.5: 846 of 876. Rank correlation (Spearman): 0.59.
- At threshold 0.3 Jev flagged 11 pairs, Snap 36, with 6 in common.
- Among the 6 common ones are 3 regulations that M1 (preamble check) treats as ISAP metadata errors:
  DU/2025/699, DU/2026/1212 and DU/2026/918. All are in the table in `results/m1_isap_metadata.md`. Among the
  Jev-only and Snap-only flags there is no `isap_differs` row.
- 28 of the 30 Snap-only flags are 7 regulations on the pay of state office employees (DU/2025/1138,
  DU/2025/356, DU/2026/401 and others). Each has the basis "art. 21(3), art. 22(2), art. 23(2), art. 24(2)" of
  the act on state office employees, and the preamble matches ISAP. Snap judges each of the four units
  separately as not covering the whole title (P 0.04–0.19; Jev 0.34–0.73). Literally the question allows this
  ("whose subject matter covers the subject in `regulation_title`"), but for the purpose of D1c these are false
  alarms.

**Examples of disagreement (hard set):**

- DU/2022/875 ("how tasks under the defence obligation are carried out") with the negative art. 326(2) of the
  Homeland Defence Act ("list of medicinal products marked OTC…"). Jev 0.71, Snap 0.00. Likewise DU/2016/1689
  (contribution method for the deposit guarantee scheme) with art. 30 of the Bank Guarantee Fund Act (the
  calculation system): Jev 0.73, Snap 0.01. Jev gives a high P to any text that has "shall specify, by way of
  regulation" and the same authority. Snap looks at the subject matter.
- DU/2025/1571 (amendment of the regulation on the TERYT register) with its true basis, art. 49 of the Public
  Statistics Act ("the detailed scope of information collected in the systems … of the TERYT register"): Jev
  0.91, Snap 0.36. This is Snap's error. Snap has 5 positives with P < 0.5 in this set, Jev 2 (P < 0.3: 3 vs 1).
- DU/2015/1834 (competition for a collective management organisation) with art. 35¹² of the Copyright Act ("For
  a collection of works, the activities … may consist of a random examination…"): both models give ≤ 0.05,
  although the pair comes from ISAP and is labelled positive. The provision contains no authorisation. Either the
  label is wrong or this is an M1 candidate. Not checked.

**Caveats:** calib and big are too easy to separate the models (ceiling). The hard set has mechanical negatives.
The m1silver set has only 26 pairs. Snap latencies were measured at concurrency 2 with parallel load from another
process.

## Task 2: D5, kind of unimplemented authorisation (`tools/d5_triage.py`)

**Question (choice `kind`):** standing / periodic / conditional / one_off / none, with the text of the provision,
the statute title and the entry-into-force date. The project passed items marked standing/periodic/conditional
on to `d5_history.py` and ranked them by P(standing).

**Set:** 95 items from `data/flags/d5_triage.jsonl` (last Jev run, 10 December). Labels taken from
`results/d5_findings.md` and `.json`:

- **standing (confirmed gaps), 23:** findings #1–#20 present in the set. #13 and #20a come from outside this list.
- **conditional, 11:** items described in the "Conditional authorisations" section (tobacco products 7d(6) and
  (10), marketing quality 4/5, motorways 6/2, emissions 16/1, fish market 62/7, wine 31, notification 35/4, CAP
  75/2, environmental information 103a/2) and fisheries 71/2 ("conditional authorisation").
- **spent, 12:** "Long-spent provisions" (a 1957 act, 1990 acts on bonds and commissions, COVID 15zzzzba(14)),
  PWKPK art. 12 and point 9, drivers 138b(2), census 41(3), energy prices 23(3). One_off or none counts as a
  correct answer.
- The other 34 rejected items (too recent, a regulation exists according to the preamble, the matter is regulated
  elsewhere) concern circumstances the question does not ask about. Used only in the top-k ranking. 15 items
  are unlabelled.

**Selection caveat:** a human read only what Jev passed. Items Jev marked one_off or none were never reviewed, so
Jev's "23/23 confirmed kept" follows from how the set was built. This selection favours Jev, not Snap.

| model | correct kind: standing / conditional / spent | total | AUC P(standing): confirmed vs cond.+spent | AUC vs all rejected | project filter: confirmed kept / spent filtered out | "standing" among 23 negatives | confirmed in top-23 (of 95) | latency median / p90 [s] | tokens / item |
|---|---|---|---|---|---|---|---|---|---|
| Jev (10 Dec, original) | 23 / 8 / 4 | 35/46 | 0.968 [0.915–1] | 0.653 | 23/23 / 4/12 | 11 | 7.2 | – | – |
| Jev (today) | 23 / 8 / 3 | 34/46 | 0.968 [0.914–1] | 0.646 | 23/23 / 3/12 | 12 | 7.1 | 0.17 / 0.20 | 709 |
| Snap | 23 / 10 / 7 | 40/46 | 0.972 [0.924–1] | 0.740 | 23/23 / 7/12 | 6 | 10.0 | 0.78 / 1.07 | 411 |
| snapfull (whole statute) | 23 / 9 / 10 | **42/46** | **1.000** | 0.722 | 23/23 / 10/12 | **4** | 10.0 | 1.98 / 8.5 (max 9.8) per statute | 55.6k per statute |

"Confirmed in top-k" is the expected number of hits with random tie-breaking: Jev gives P(standing) = 0.99 to
several dozen items. Top-10 / top-40: Jev 2.5 / 13.0; Snap 4.0 / 17.0; snapfull 3.0 / 14.0. Jev repeated today
gave the same kind for 94 of 95 items as on 10 December. Jev and Snap agree on 86 of 95.

**Examples of disagreement:**

- **Energy prices, art. 23(3)** ("The Council of Ministers shall specify … how the price cap for generators is
  calculated"). Jev: standing, Snap: standing, snapfull: **one_off** (P(standing) 0.30). On its own the provision
  looks standing. It is spent because of art. 39 (a write-off for 1.12.2022–31.12.2023), which is visible only in
  the full text of the statute. In the same way snapfull corrected drivers 138b(2) (Jev 0.90 → 0.06), COVID
  15zzzzba(14) (0.81 → 0.05) and PWKPK art. 12 point 9 (0.57 → 0.01; "Until the entry into force of art. 647…"
  sits in the common part of the article).
- **1990 acts, bonds (art. 3⁷(4))** ("The Minister of Finance shall specify … the terms of the bond issue").
  Jev: standing (0.54 and 0.75), Snap: one_off (0.15 and 0.08). Here the title and date of the statute decided it,
  and Jev had them too.
- **CAP Strategic Plan, art. 75(2)** (reducing the aid amount on information from the President of the Agency):
  Jev standing 0.63, Snap conditional 0.34, snapfull conditional 0.01. The opposite case is environmental
  information art. 103a(2) ("the Council of Ministers shall specify a strategic investment"): single-item Snap
  conditional, snapfull standing (0.43), so full context did not help here. All three variants get fisheries
  71/2 and the 1957 act art. 1 point 2 wrong.

**Caveats:** 46 items with a kind label. The AUC intervals overlap, and the difference of 34 vs 40 vs 42 correct
is a few items. The "spent" labels for the 1957 and 1990 acts follow a sentence about the whole acts in
`d5_findings.md`; for the 1990 act (DU/1991/7) art. 3¹⁰ is left out because the description does not mention it.
In snapfull three statutes were cut, and items of the same statute share one request.

## Task 3: `m1_preamble.py` and `d5_history.py`

Neither calls Jev. `m1_preamble.py` only reads Jev's output (`d1c_jev.jsonl`, P < 0.3) to pick regulations for
the preamble-vs-ISAP comparison. `d5_history.py` reads `d5_triage.jsonl` (kinds standing/periodic/conditional).
Both are deterministic, so there is nothing to compare. Swapping the model affects them indirectly, as tasks 1
and 2 show: the production set for M1 would grow from 11 to 36 pairs, and fewer spent items would reach
`d5_history`. The only other use of Jev in the ledger is a transcript triage (0.0292 $). It has no labels.

## Cost and latency

| | Jev | Snap (1 item / request) | snapbatch (40 / request) | snapfull (statute / request) |
|---|---|---|---|---|
| tokens per D1 item (same state) | 724–744 | 435–452 | 422–439 | – |
| tokens per D5 item | 709 | 411 | – | 55.6k per statute (5.28M total, 72 requests) |
| input list price | $0.042 / 1M | $0 (promotion until 13.12.2026), then $0.04 / 1M | same | same |
| cost of this study | $0.0215 (≈511k tok.) | $0 (0.98M tok.) | $0 (0.26M tok.) | $0; after the promotion ≈$0.21 |
| cost of 876 D1c pairs | $0.028 (10 Dec) | $0 (405k tok.); after the promotion ≈$0.016 | – | – |
| latency median / p90 | 0.17 / 0.20 s | 0.38–0.94 / 0.46–1.32 s (load-dependent) | 4–10 s per 26–40 items (≈0.2 s/item) | 1.98 / 8.5 s |
| throughput in practice | 300 requests in 20 s (16 threads) | 300 in 143 s, 876 in 391 s (2 threads) | 300 items in 30 s | 95 items in 147 s |
| errors / 429 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |

## Recommendation for the project

1. **D5 (kind of authorisation): replace Jev with the snapfull variant.** The state is the whole statute and the
   questions cover all items of the statute in one request. On 46 labelled items: 42 correct against 34; among
   23 negatives 4 false "standing" against 12; AUC 1.000 against 0.968; none of the 23 confirmed lost. Jev's
   typical error (a provision spent through another article or a transitional provision) Snap catches only when
   it sees the whole statute. After the promotion a full run costs about $0.20. Jev can stay as a fast, cheap
   backup signal.
2. **D1c (authorisation): Snap as a second judge, not a replacement.** On hard negatives Snap catches 92% of the
   bad pairs against 75% for Jev. In production, however, it gives 3 times as many flags, and 28 of the 30 extra
   ones come from regulations with several legal bases. In practice: flag a pair when P(Jev) < 0.3, or when
   P(Snap) < 0.3 and the regulation has only one basis in that statute. Alternatively, change the question so
   that with several bases partial coverage of the subject is enough. That would be a new version of the
   question and would need its own calibration.
3. **snapbatch (40 pairs per request)** gives quality between Jev and single-item Snap (hard: AUC 0.976) and about
   4 times the throughput of single-item Snap at 2 threads. Worth it for large runs under a concurrency limit.
4. **Where Jev stays:** tasks that need hundreds of requests per second or answers under 0.2 s (transcript and log
   triage). At current prices cost does not decide: both rates are about $0.04 per million tokens, and Snap counts
   about 40% fewer tokens for the same text.
5. Whatever the model, results are still only pointers: a flag is an artefact until the provision has been read.
   The labelled sets are small. Before switching D5, rerun snapfull on the items Jev rejected as one_off/none
   (10 items, never read), because that is the only way to measure whether Jev lost anything.
