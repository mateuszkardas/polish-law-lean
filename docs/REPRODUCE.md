# Odtwarzanie wyników

Wszystko poniżej działa bez kluczy API. Klucze są potrzebne tylko do opcjonalnego triage przez Jev (D5).
Pobieranie z API ELI jest grzeczne (najwyżej ok. 5 zapytań na sekundę, PDF-y 1 na sekundę) i w całości
cache'owane w `data/cache/` (gitignored). Pierwsze pełne pobranie trwa wiele godzin.

## 1. Środowisko

```bash
uv venv --python 3.13 .venv
uv pip install --python .venv/bin/python pymupdf pyyaml
git clone https://github.com/lexifina/poland-law vendor/poland-law   # korpus ustaw (CC0)
# Lean: elan + toolchain z lean/lean-toolchain (leanprover/lean4:v4.36.0)
```

## 2. Dane

```bash
.venv/bin/python tools/ingest_corpus.py                # vendor/poland-law -> data/acts.jsonl, data/units.jsonl
.venv/bin/python tools/eli_fetch.py lists              # listy pozycji Dz.U. z ELI
.venv/bin/python tools/eli_fetch.py details            # szczegóły obowiązujących aktów
.venv/bin/python tools/pdf_fetch.py basis              # teksty ustaw będących podstawą rozporządzeń
.venv/bin/python tools/pdf_fetch.py statutes           # teksty obowiązujących ustaw
.venv/bin/python tools/pdf_fetch.py regs               # teksty rozporządzeń (preambuły do D1 i M1)
.venv/bin/python tools/pdf_units.py --all              # PDF -> data/units_pdf.jsonl
```

## 3. Detektory

```bash
# D1: delegacje rozporządzeń
.venv/bin/python tools/d1_delegations.py               # -> data/flags/d1.jsonl
.venv/bin/python tools/d1_transitional.py [--fetch]    # zdania przejściowe -> data/d1_transitional_auto.jsonl
.venv/bin/python tools/d1_fault_triage.py 2005         # triage D1 -> data/flags/d1_triage.jsonl
.venv/bin/python tools/d1_repeal_locate.py DU/RRRR/POZ # akt uchylający podstawę danego rozporządzenia
# M1: metadane ISAP a preambuła
.venv/bin/python tools/m1_preamble.py && .venv/bin/python tools/m1_report.py
# D2/D3: odesłania w ustawach
.venv/bin/python tools/d2_refs.py                      # -> data/flags/d2.jsonl, refgraph.jsonl
.venv/bin/python tools/d2_triage.py                    # opcjonalnie: lokalny LLM (OpenAI-compatible :8000)
.venv/bin/python tools/d2_stale_table.py               # -> results/d2_stale_refs.md
# D5 i D7: upoważnienia i przepisy „zachowują moc”
.venv/bin/python tools/d5_unimplemented.py             # -> data/flags/d5.jsonl
.venv/bin/python tools/d5_triage.py                    # opcjonalnie: Jev (TYPESAFE_AI_API_KEY, przez tools/budget.py)
.venv/bin/python tools/d5_history.py
.venv/bin/python tools/d7_preserved.py                 # -> data/flags/d7.jsonl, results/d7_worklist.md
```

Ręcznie zweryfikowane dane, z których korzysta generator Lean, są w repo:

- `results/d3_findings.json`;
- `results/d5_findings.json`;
- `data/d1_transitional.jsonl` (wpisy z polem `reg` pochodzą z triage D1, opis w `results/d1_triage.md`);
- `data/d1_reviewed_missing.jsonl`.

## 4. Lean

```bash
.venv/bin/python tools/gen_lean.py        # D1 -> lean/PlLaw/D1/C*.lean (data migawki = dzisiejsza)
.venv/bin/python tools/gen_lean_d3.py     # D3 -> lean/PlLaw/D3/Findings.lean
.venv/bin/python tools/gen_lean_d5.py     # D5 -> lean/PlLaw/D5/Findings.lean
cd lean && lake build
```

Statusy ISAP i teksty się zmieniają, więc nowy przebieg w innym dniu może dać trochę inne liczby, niż podaje
`results/REPORT.md` (stan na 10.12.2026).
