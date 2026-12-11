# polish-law-lean

An agent pipeline that read all of Poland's statutes in force and checked them, and the regulations issued
under them, for drafting defects you can prove from the text and the official data alone: references to
repealed or non-existent provisions, regulations that outlived their legal basis, regulations the law
requires but nobody issued, references to EU acts that are no longer in force, and wrong metadata in the
official database. Selected findings are stated in Lean 4 and checked against the official data.

Snapshot: **11 December 2026**. The law changes every week; some of these defects will be fixed by the time
you read this (two already have corrections enacted, in force from 2027).

## What it found

Every item below was verified before it went in: Claude read the provision, its amendment history and the
transitional provisions. None of it has been reviewed by a lawyer.
Detailed write-ups are in Polish, in [`results/`](results/).

| class | what | confirmed |
|---|---|---|
| D3 | a statute refers to a provision that was repealed or never existed | 52 |
| D6 | an internal defect visible only in the whole text: a reference to a unit with different content, two rules for one situation, a term defined one way and used another | 101 (61 minor) |
| D8 | a statute relies on an EU act that is no longer in force | 30 |
| D1 | a regulation lost its statutory basis, but the official database still lists it as in force | 22 |
| D5 | the statute says a regulation "shall be issued"; none exists | 20 |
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
| **SubQ Savant** (4M-token context) | read every statute in force **in full**, several per request, and listed internal defects with exact quotes (D6) | $9.16 total |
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
- 636 indications. Read 366 so far; confirmed ~14 % (a defect in the law, not a model error).
- Reading the whole corpus is cheap and fast; verification is the bottleneck.

Decision models gain from long context as well. Classifying whether a delegation is still live, Snap with the
whole statute as state got 42/46 right, against 40/46 for Snap and 34/46 for Jev on the single provision.
Small labelled set, details and raw outputs in [`docs/snap_vs_jev.md`](docs/snap_vs_jev.md).

## Lean

Lean does not interpret the law. It checks facts on the data: that on a given date the target of a reference
is repealed, that a delegation has no regulation, that a regulation's basis no longer exists, and since when.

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
- The corpus is statutes and regulations from Dziennik Ustaw. 270 lower-confidence Savant indications are
  still unread.
- We do not claim these defects were unknown.

## Credits

Inspired by [Lexifina](https://github.com/lexifina/poland-law) (whose CC0 corpus of Polish statutes this
builds on) and by [Nomystria](https://github.com/michalasobczak/nomystria-polskie-prawo-lean), which reviews
Polish statutes in Lean with a different method. Official data: the Sejm ELI API and ISAP; EU acts
from CELLAR.

## License

Code: MIT. Findings and documentation: CC BY 4.0. Polish legal texts are not subject to copyright
(art. 4 of the Polish Copyright Act).
