# Audyt dat D3 (12.12.2026)

## Dlaczego

Czytelnik na X zgłosił, że według repozytorium art. 130 Prawa o ruchu drogowym uchylono 19.01.2013, a naprawdę
4.06.2018 (D3 #2). Przyczyna: datę uchylenia wzięliśmy z głównego terminu wejścia w życie noweli (DU/2011/151),
bez sprawdzenia wyjątków w jej przepisie końcowym i późniejszych przesunięć. Lean tego nie wyłapie, bo sprawdza
spójność danych (data odesłania wobec daty zniknięcia celu), a nie ich zgodność ze źródłem. Dlatego sprawdziliśmy
wszystkie 82 odesłania D3 w ten sam sposób.

## Metoda

- `tools/d3_date_audit.py`: dla każdego znaleziska paczka tekstów: tekst ogłoszony aktu, który usunął cel
  (w tym przepis o wejściu w życie), jego tekst jednolity, jeśli jest, albo teksty ustaw, które go zmieniały,
  oraz daty z ELI. Pięć paczek po 1,6–2,9 mln znaków (ok. 0,4–0,8 mln tokenów na wywołanie) poszło do SubQ
  Savant. Model miał wskazać przepis uchylający, cytat, termin wejścia w życie tego konkretnego punktu (z wyjątkami)
  i przepisy przejściowe. Koszt 0,47 $.
- Każdy werdykt „źle” lub „nie da się ustalić” sprawdziliśmy ręcznie w tekście ogłoszonym.

## Wynik

| werdykt Savanta | liczba | po lekturze |
|---|---|---|
| data zgodna | 59 | bez zmian |
| data niezgodna | 4 | 3 poprawione (F02, F49, F03); F36a to cel, który nigdy nie istniał (już tak oznaczony) |
| nie da się ustalić | 19 | wszystkie sprawdzone ręcznie, daty dobre |

Poprawione:

- **F02 i F49 (D3 #2, #49):** PoRD art. 130 uchylony przez art. 125 pkt 13 DU/2011/151, który według art. 139
  pkt 3 (w brzmieniu po zmianach) wszedł w życie 4.06.2018, a nie 19.01.2013. #49 okazał się duplikatem #2.
- **F03 (D3 #3):** art. 105 ust. 1 ustawy o kierujących pojazdami zmieniony przez art. 29 pkt 6 lit. a DU/2015/2281.
  Ta ustawa weszła w życie 1.01.2016, ale pkt 6 był wyjątkiem: najpierw 1.01.2017 (art. 45 pkt 2), potem
  4.06.2018 (art. 7 DU/2016/2001). Nasza data 1.01.2016 była zła. Znalezisko się utrzymuje: obecny art. 100aa PoRD
  obowiązuje od tego samego dnia, więc odsyła do nieistniejącego punktu od pierwszego dnia.

Sprawdzone ręcznie i bez zmian (Savant nie znalazł przepisu albo daty):

- F25 (PoRD art. 127): uchylony razem z rozdziałem 4 działu IV (art. 125 pkt 10 lit. j DU/2011/151), którego nie
  ma wśród wyjątków; data 19.01.2013 dobra.
- F47, F52 (Prawo bankowe art. 9d): art. 68 pkt 10 DU/2015/1513 („uchyla się art. 9d i art. 9e”), bez wyjątku,
  30 dni od ogłoszenia 1.10.2015, czyli 1.11.2015.
- F46 (Prawo oświatowe art. 122 ust. 3): art. 23 DU/2025/769, bez wyjątku, 13.07.2025.
- F21a, F21b (ustawa o zawodach lekarza art. 16ph, 16pc, nigdy niewprowadzone w życie): art. 13 DU/2022/2770 zmienia
  ustawę nowelizującą z 2020 r. i wchodzi w życie z dniem ogłoszenia (27.12.2022).
- F19b, F19e: obwieszczenie Prezesa TK z 18.12.1997 (Dz.U. Nr 157 poz. 1040) nie ma przepisu o wejściu w życie,
  przepis traci moc z dniem ogłoszenia; 23.12.1997 według danych ISAP (lexifina `akty.csv`), w samym numerze Dz.U.
  daty nie ma.
- F37a–d: data 30.04.2018 to dzień, w którym upadł pomost z art. 86 przepisów wprowadzających SDG (art. 192
  DU/2018/650 uchylił SDG), a nie dzień uchylenia samego Prawa działalności gospodarczej. Tak opisano to w #37.
- F22, F31, F32, F33, F36b, F36e, F41: cele, które nigdy nie istniały (`never_existed`), więc nie ma czego datować.

## Drugie zgłoszenie: reguła „luki po rozdziale uchylonym”

`tools/unitindex.py` traktował artykuł nieobecny w tekście, ale leżący za „Rozdział … (uchylony)”, jako uchylony,
bez sprawdzenia, czy kiedykolwiek istniał. Teraz zwraca osobny stan `repealed_gap`. Sześć znalezisk D3 opierało
się na tej regule; wszystkie cele istniały:

- F16, F24b (Prawo farmaceutyczne art. 107a): tekst w noweli DU/2015/1991 („Art. 107a. 1. Szkolenie
  specjalizacyjne …”).
- F24a (art. 107zf): art. 90 i 94 DU/2021/97 („ciągłym szkoleniu, o którym mowa w art. 107zf”).
- F25 (PoRD art. 127): art. 137 DU/2011/151 („art. 127 ust. 4”).
- F26a, F26b (PoRD art. 70c, 70zm): tekst jednolity DU/2022/988; rozdziały 1a–1c uchylone przez art. 72 DU/2023/919.

## Wnioski

- Przy każdej dacie uchylenia trzeba czytać przepis końcowy noweli i jego późniejsze zmiany; główny termin
  wejścia w życie nie wystarcza. Błąd dotyczył 3 z 82 odesłań (2 znaleziska), wszystkie z tej samej przyczyny.
- Ten sam audyt warto powtórzyć dla dat D5 (since, lostOn, keptFrom).

## Audyt dat D5 (ten sam wieczór)

- `tools/d5_date_audit.py`: 26 upoważnień, tekst ustawy z upoważnieniem i tekst ogłoszony aktu z przepisem
  przejściowym („zachowują moc … nie dłużej niż”), 4 paczki, 0,27 $. `tools/d5_since_audit.py`: daty „since”
  (od kiedy upoważnienie ma obecne brzmienie) wobec tekstów ogłoszonych nowelizacji, które zmieniały dany artykuł,
  9 paczek, 0,58 $.
- Poprawione:
  - **D13** (D5 #13, art. 31j ustawy o świadczeniach): 18 miesięcy od 23.07.2017 kończy się 23.01.2019 (art. 112
    k.c.), więc pierwszy dzień bez rozporządzenia to 24.01.2019, a nie 23.01.2019. Tak samo ELI liczy w #4
    (2.10.2020). Opis: „obowiązywało do 23.01.2019”.
  - **D07** (D5 #7): przepis przejściowy to art. 60 ust. 1 pkt 4 DU/2017/624, nie art. 34 ust. 1 pkt 4 (daty bez
    zmian).
  - **D5 #17:** termin 1.07.2024 wynika z art. 27 pkt 2 DU/2023/1963, nie z „art. 22 pkt 2” (data bez zmian).
- Wszystkie 20 dat „since” zgodne (D10, D17 i D20 sprawdzone ręcznie, bo Savant nie miał właściwego tekstu).
  Pozostałe daty utraty mocy zgodne albo bez przepisu przejściowego do sprawdzenia (utrata mocy wraz z podstawą).
