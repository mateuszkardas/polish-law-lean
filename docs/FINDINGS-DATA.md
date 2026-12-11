# Ustalenia o danych (czytaj przed pisaniem parserów)

Stan na 2026-12-10.

## API ELI
- `api.sejm.gov.pl` ma WAF, który zablokował nasz adres po serii ciężkich zapytań `search?limit=500`.
  Lustro `https://eli.gov.pl/api/...` zwraca to samo JSON i działa. Tempo maks. 2 req/s (`tools/eli_fetch.py`).
- Listy roczne `/acts/DU/<rok>` zwracają WSZYSTKIE pozycje roku ze statusem, w jednym zapytaniu.
- Statusy (DU, wszystkie lata): uchylony 17850, obowiązujący 17776, uznany za uchylony 17133, bez statusu 16693,
  wygaśnięcie aktu 7588, akt jednorazowy 6912, akt objęty tekstem jednolitym 6144,
  **nieobowiązujący - uchylona podstawa prawna 5426**, akt posiada tekst jednolity 2681, …
  ISAP sam oznacza rozporządzenia, które straciły podstawę; detektor D1 szuka tych, których NIE oznaczył.
- Szczegóły aktu: `references` zawiera m.in. `Podstawa prawna`, **`Podstawa prawna z art.`** (`{"id","art"}`,
  np. `"art. 21 ust. 2"`, `"art. 98(1) par. 4"`, gdzie `(1)` oznacza indeks górny), `Akty wykonawcze` (odwrotność),
  `Inf. o tekście jednolitym` (lista t.j., najnowszy pierwszy), `Akty uchylone`, `Akty zmienione`, `Odesłania`, `Orzeczenie TK`.
- W polu `art` zdarzają się literówki ISAP: `"art. 45 ust. i pkt 1"`, `"art. 77(3) pat. 1"`, `"art. 14lc"`.
  To osobna kategoria znalezisk: błędy metadanych ISAP.
- **Od 2025 r. teksty jednolite mają tylko PDF** (2018–2024: HTML ~650–780/rok; 2025: 0 HTML / 589 PDF;
  2026: 0 / 502). Typy plików: `O` ogłoszony PDF, `T` tekst, `U` „ujednolicony” (`...Lj.pdf`).

## Korpus Lexifiny (`vendor/poland-law`)
- Ma ~1600 ustaw, ale **brakuje wielu kluczowych** (Prawo budowlane, ustawa o podatku akcyzowym, Prawo oświatowe,
  o cudzoziemcach, o finansach publicznych…), bo mają tabele lub załączniki. W D1 to ~80% podstaw „unverifiable”.
- Teksty są z HTML, więc zwykle z t.j. ≤ 2024 (poza kodeksami, które czytano z PDF). Pole `tj_state` w acts.jsonl.
- Pliki mogą zaczynać się od nagłówków `## Rozdział …` przed `# Art. N.`.
- Artykuły uchylone w całości nie mają plików, tylko nagłówek `## (zawierający art. 19-21 - uchylony)` (22×)
  albo plik zakresowy `# Art. 164-179.` (244×). Ingest rozwija je na pojedyncze jednostki.
- Indeksy górne: `22¹ᵃ` → adres `art:22^1a`.
- „(pominięty)” w t.j. NIE znaczy „uchylony” (przepisy pominięte w tekście jednolitym).
