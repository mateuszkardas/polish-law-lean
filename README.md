# polish-law-lean

An agent pipeline that read all of Poland's statutes in force and checked them, and the regulations issued
under them, for drafting defects you can prove from the text and the official data alone: references to
repealed or non-existent provisions, regulations that outlived their legal basis, regulations the law
requires but nobody issued, references to EU acts that are no longer in force, and wrong metadata in the
official database. Selected findings are restated in Lean 4 as theorems over dates extracted from the official
data (see [Lean](#lean) for what that does and does not check).

Snapshot: **13 December 2026**. The law changes every week; some of these defects will be fixed by the time
you read this (two already have corrections enacted, in force from 2027).

## What it found

Every item below was verified before it went in: Claude read the provision, its amendment history and the
transitional provisions. None of it has been reviewed by a lawyer.
Detailed write-ups are in Polish, in [`results/`](results/). The quotes of the headline findings are checked
character by character against the current official texts by a script with no model in the loop
([`tools/verify_quotes.py`](tools/verify_quotes.py), output in [`results/quote_check.md`](results/quote_check.md)).

| class | what | confirmed |
|---|---|---|
| D3 | a statute refers to a provision that was repealed or never existed | 51 |
| D6 | an internal defect visible only in the whole text: a reference to a unit with different content, two rules for one situation, a term defined one way and used another | 153 (105 minor) |
| D9 | a court described the defect in a ruling, and the provision still reads the same today | 27 (15 minor) |
| D8 | a statute relies on an EU act that is no longer in force | 30 |
| D1 | a regulation lost its statutory basis, but the official database still lists it as in force | 22 |
| D5 | the statute says a regulation "shall be issued"; none exists | 21 |
| M1, D4 | wrong metadata in ISAP/ELI (legal basis, entry-into-force dates, status) | 50 + 41 |

Three examples:

- A delegation added to the Government Protection Bureau act lived for **5 days**; the regulation issued under it
  lived for **3 days**. The official database has listed that regulation as in force for 8 years.
- Since 2011 the provision that says which mayor may license city bus lines, and within what boundaries,
  points to a definition that was repealed. The fix was enacted, then postponed every year from 2016 to 2022,
  then repealed in 2023. A transitional rule papered over it until 1 January 2026. Nothing does now.
- A vaccination in a pharmacy is paid "from the Fund". In this statute "the Fund" is defined in another
  article as the vaccine injury compensation fund. The 2023 amendment copied the phrase from the reimbursement
  act, where "the Fund" means the national health fund. Read on its own, the provision looks fine.

The full list with sources: [`results/REPORT.md`](results/REPORT.md) and the per-class files.

## How it works

Deterministic Python detectors do the bulk work. The triage models point at places worth reading; a flag
counts only after the provision has been read and checked.

| who | role | cost |
|---|---|---|
| **SubQ Savant** (4M-token context) | read every statute in force **in full**, several per request, and listed internal defects with exact quotes (D6) | $9.16 for all statutes |
| **SubQ Snap 1.3** (decision model) | second judge: ranked Savant's indications with the **whole statute** as state | free during the launch promo |
| **TypeSafe Jev** (decision model) | first-pass triage of regulations and delegations (D1, D5) | ~$0.10 |
| **Qwen** (local, llama-server) | filtered parser artefacts in reference flags (D2, D8) | $0 |
| **Claude** (Claude Code, Opus) | wrote the pipeline, verified every finding against the text and its history, wrote the Lean | subscription |
| a human | picked the tools, set the direction, kept the budget | coffee |
| a dog named Malina | enforced breaks away from the screen | treats |

### Where Savant's long context matters

[`tools/d6_bundle.py`](tools/d6_bundle.py) packs whole statutes into requests of up to ~1M characters and asks
Savant for defects that are visible only inside one act: a reference to a paragraph that now says something
else, two provisions prescribing different outcomes for the same situation, a term defined in one article and
used differently in another. These defects span the whole document. A retrieval pipeline that hands a
model the provision under review, without the definition section or the transitional chapter, cannot see them.

- Wave 5: 1,133 statutes, 84 million characters, **1 h 44 min, $6.50**. With earlier waves, 1,169 of 1,177
  statutes in force (8 have no text in the official API).
- 636 indications, all read; 119 confirmed as D6 (~19 %; the rest did not hold up on reading:
  model errors, intentional exceptions, defects already listed elsewhere).
- Savant also audited all 82 repeal dates behind D3 against the final provisions of the amending acts (bundles of
  1.6–2.9M characters, $0.47). Two findings had a wrong date, taken from an act's main entry-into-force date
  instead of the exception for that very point; both are corrected ([`results/d3_date_audit.md`](results/d3_date_audit.md)).
- Reading the whole corpus is cheap and fast; verification is the bottleneck.

Decision models gain from long context as well. Classifying whether a delegation is still live, Snap with the
whole statute as state got 42/46 right, against 40/46 for Snap and 34/46 for Jev on the single provision.
Small labelled set, details and raw outputs in [`docs/snap_vs_jev.md`](docs/snap_vs_jev.md).

## Court rulings (D9)

Courts sometimes say in their reasons that a statute is defective. The pipeline mined open collections of Polish
rulings: administrative courts ([JuDDGES](https://huggingface.co/JuDDGES) `pl-nsa`, CC BY 4.0, data to early 2025),
common courts from JuDDGES, the Supreme Court and common courts from [SAOS](https://www.saos.org.pl), and the public
procurement appeals body (KIO). Snap triaged passages, Savant extracted the claimed defect, a second Savant pass
compared it with the whole current statute, and Claude read every candidate.

- **27 defects** described by a court whose provision reads the same today ([`results/d9_findings.md`](results/d9_findings.md)).
  More than a third of the defects the administrative courts described had already been fixed by the legislator.
- The headline: in II AKa 97/23 (24 July 2025) the Wrocław Court of Appeal would not apply a criminal provision of
  the explosives precursors act because it refers to a repealed EU regulation, the same defect the EU-reference
  detector had flagged on its own (D8 #5).
- In about **1,030 rulings** the court, in its own voice, calls something a legislator's error, oversight or
  inconsistency (Snap separated the court's voice from quoted parties and denials; samples read by hand): ~800
  administrative, ~230 common courts and the Supreme Court, a handful in KIO ([`results/d9_phrase_stats.md`](results/d9_phrase_stats.md)).
- SAOS access: its public, documented JSON API ([`tools/saos.py`](tools/saos.py)), at most 2 requests per second,
  with responses cached. SAOS's robots.txt disallows `/api/` for crawlers; this was a rate-limited API client, not a
  crawl, but if you reuse the code, consider asking SAOS first.

## Lean

Lean does not interpret the law. It checks facts on the data: that on a given date the target of a reference
is repealed, that a delegation has no regulation, that a regulation's basis no longer exists, and since when.

This is not a formalisation of the law: no rules or exceptions of the statutes are encoded. The theorems check
that the conclusions follow from dates we extracted from the sources; they do not check that the dates were
extracted correctly. A reader found exactly such a wrong date, which Lean could not catch (see the audit above).
Encoding the rules themselves and checking them against the text is the next step.

```bash
cd lean && lake build    # Lean 4.36, no dependencies, ~3 s
```

Example from [`lean/PlLaw/D3/Findings.lean`](lean/PlLaw/D3/Findings.lean): `dangling_now` lists every reference
that is dangling on the snapshot date, proved by `decide` over the ELI data; `born_dead` lists those dangling
from the day they were enacted.

## Repository

| path | what |
|---|---|
| `results/` | findings (Polish), raw Savant and Snap outputs, `snap_vs_jev/` study |
| `lean/` | Lean 4 model and one theorem per finding (D1, D3, D5) |
| `tools/` | the pipeline: fetchers, detectors, model clients, Lean generators |
| `data/` | hand-verified inputs, detector flags, `spend.jsonl` (every paid call) |
| `docs/` | [how to reproduce](docs/REPRODUCE.md), data notes, [Snap vs Jev](docs/snap_vs_jev.md) |

The raw corpus (about 20 GB of official texts) is not in the repo; [`docs/REPRODUCE.md`](docs/REPRODUCE.md)
fetches it. API keys come from the environment or `.env`.

## Limits

- Not legal advice, and not an official text of the law. Links lead to the official sources.
- The corpus is statutes and regulations from Dziennik Ustaw. Regulations were checked through their legal
  basis and metadata, not read in full.
- We do not claim these defects were unknown.

## Credits

Inspired by [Lexifina](https://github.com/lexifina/poland-law) (whose CC0 corpus of Polish statutes this
builds on) and by [Nomystria](https://github.com/michalasobczak/nomystria-polskie-prawo-lean), which reviews
Polish statutes in Lean with a different method. Official data: the Sejm ELI API and ISAP; EU acts
from CELLAR.

## License

Code: MIT. Findings and documentation: CC BY 4.0. Polish legal texts are not subject to copyright
(art. 4 of the Polish Copyright Act).
