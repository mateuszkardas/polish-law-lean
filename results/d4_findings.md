# D4: metadane ELI (2026-12-11)

Detektory deterministyczne, bez modeli, na danych z cache (`data/cache/eli/act/DU`, 21 884 akty, w tym wszystkie
obowiązujące). Narzędzia: `tools/d4_metadata.py` (spójność pól i relacji ELI, wynik `results/d4_flags.json`)
i `tools/d4_entry.py` (data wejścia w życie z ELI a przepis o wejściu w życie w tekście aktu, wynik
`results/d4_entry_flags.jsonl`). Każdą pozycję poniżej przeczytano w tekście aktu. Sprzeczności D4-B sprawdzono
też w żywym API ELI 11.12.2026 (cache nie był nieaktualny).

## D4-A. Data wejścia w życie w ELI/ISAP niezgodna z tekstem aktu (24)

`d4_entry.py` sprawdził 16,6 tys. obowiązujących aktów z tekstem. Dla 14,7 tys. rozpoznał przepis o wejściu
w życie (z dniem ogłoszenia, z dniem następnym, po upływie N dni/miesięcy, z dniem D miesiąca RRRR) i policzył
datę z dnia ogłoszenia (`promulgation`). Niezgodnych było 363 po poprawce parsera. Większość to artefakty
(stare zeszyty Dziennika Ustaw z kilkoma aktami w jednym PDF-ie, przepisy „z wyjątkiem”, terminy przesunięte
później nowelizacją). Do raportu wzięliśmy tylko klasę o jednoznacznym mechanizmie: różnica o rok albo
o miesiąc (literówka w roku lub miesiącu), akt bez nowelizacji, które mogłyby przesunąć termin, i przepis
o wejściu w życie przeczytany w kontekście właściwego aktu. Odrzucone przy czytaniu: DU/1990/173 i
DU/2006/1847 (przepis z innego aktu w tym samym zeszycie), DU/2001/1475 i DU/2004/1702 (jw.), DU/1997/484
(przypis tekstu jednolitego), DU/2011/1010, DU/2012/74, DU/2017/793 (akty nowelizowane, termin mógł być
przesunięty).

| akt | ELI entryIntoForce | wg tekstu aktu | przepis o wejściu w życie | ogłoszenie (ELI) |
|---|---|---|---|---|
| DU/2002/1067 Ustawa z dnia 5 czerwca 2002 r. o zmianie ustawy o zasadach ewidencji i identyfikacji poda… | 2002-08-24 | **2002-09-24** | „po upływie 14 dni od dnia ogłoszenia” | 2002-09-09 |
| DU/2002/1406 Rozporządzenie Prezesa Rady Ministrów z dnia 7 października 2002 r. w sprawie grup zaszere… | 2002-10-30 | **2002-11-30** | „po upływie 14 dni od dnia ogłoszenia” | 2002-11-15 |
| DU/2005/834 Ustawa z dnia 15 kwietnia 2005 r. o zmianie ustawy o jakości handlowej artykułów rolno-spo… | 2005-06-09 | **2005-07-09** | „po upływie 30 dni od dnia ogłoszenia” | 2005-06-08 |
| DU/2008/55 Rozporządzenie Rady Ministrów z dnia 15 stycznia 2008 r. zmieniające rozporządzenie w spra… | 2007-01-21 | **2008-01-21** | „z dniem ogłoszenia” | 2008-01-21 |
| DU/2010/1462 Ustawa z dnia 22 października 2010 r. o ratyfikacji Konwencji UNESCO w sprawie ochrony nie… | 2010-12-15 | **2010-11-14** | „po upływie 14 dni od dnia ogłoszenia” | 2010-10-30 |
| DU/2010/349 Rozporządzenie Ministra Spraw Wewnętrznych i Administracji z dnia 18 marca 2010 r. zmienia… | 2010-03-24 | **2010-04-23** | „po upływie 14 dni od dnia ogłoszenia” | 2010-04-08 |
| DU/2010/896 Rozporządzenie Ministra Sprawiedliwości z dnia 7 lipca 2010 r. w sprawie trybu wypłaty zas… | 2010-07-13 | **2010-08-13** | „z dniem 13 sierpnia 2010 r.” | 2010-07-22 |
| DU/2012/618 Ustawa z dnia 27 kwietnia 2012 r. o ratyfikacji Umowy między Rzecząpospolitą Polską a Bali… | 2012-05-15 | **2012-06-15** | „po upływie 14 dni od dnia ogłoszenia” | 2012-05-31 |
| DU/2013/997 Rozporządzenie Ministra Rolnictwa i Rozwoju Wsi z dnia 12 lipca 2013 r. w sprawie wysokośc… | 2013-09-14 | **2013-10-15** | „po upływie 14 dni od dnia ogłoszenia” | 2013-09-30 |
| DU/2014/1705 Rozporządzenie Krajowej Rady Radiofonii i Telewizji z dnia 17 listopada 2014 r. w sprawie … | 2014-12-04 | **2015-12-04** | „po upływie 12 miesięcy od dnia ogłoszenia” | 2014-12-03 |
| DU/2014/21 Rozporządzenie Ministra Spraw Wewnętrznych z dnia 30 grudnia 2013 r. zmieniające rozporząd… | 2013-01-08 | **2014-01-08** | „z dniem następującym po dniu ogłoszenia” | 2014-01-07 |
| DU/2015/561 Rozporządzenie Prezesa Rady Ministrów z dnia 18 marca 2015 r. w sprawie określenia wzorów … | 2015-04-08 | **2015-05-08** | „po upływie 14 dni od dnia ogłoszenia” | 2015-04-23 |
| DU/2016/6 Rozporządzenie Ministra Spraw Wewnętrznych i Administracji z dnia 23 grudnia 2015 r. w spr… | 2015-01-05 | **2016-01-05** | „z dniem następującym po dniu ogłoszenia” | 2016-01-04 |
| DU/2017/195 Rozporządzenie Ministra Rozwoju i Finansów z dnia 17 stycznia 2017 r. w sprawie testu umie… | 2017-01-15 | **2017-02-15** | „po upływie 14 dni od dnia ogłoszenia” | 2017-01-31 |
| DU/2018/2443 Rozporządzenie Ministra Inwestycji i Rozwoju z dnia 10 grudnia 2018 r. zmieniające rozporz… | 2019-01-29 | **2018-12-29** | „z dniem następującym po dniu ogłoszenia” | 2018-12-28 |
| DU/2018/968 Rozporządzenie Ministra Finansów z dnia 16 maja 2018 r. w sprawie zgłaszania informacji o … | 2018-10-13 | **2019-10-13** | „z dniem 13 października 2019 r.” | 2018-05-22 |
| DU/2019/1908 Rozporządzenie Ministra Gospodarki Morskiej i Żeglugi Śródlądowej z dnia 30 września 2019 … | 2019-08-01 | **2020-08-01** | „z dniem 1 sierpnia 2020 r.” | 2019-10-09 |
| DU/2019/2005 Ustawa z dnia 30 sierpnia 2019 r. o zmianie ustawy - Prawo pocztowe oraz ustawy - Prawo te… | 2019-10-23 | **2019-11-23** | „z dniem 23 listopada 2019 r.” | 2019-10-23 |
| DU/2021/1102 Rozporządzenie Ministra Spraw Wewnętrznych i Administracji z dnia 17 czerwca 2021 r. w spr… | 2021-06-01 | **2021-07-01** | „z dniem 1 lipca 2021 r.” | 2021-06-21 |
| DU/2025/1600 Rozporządzenie Ministra Rolnictwa i Rozwoju Wsi z dnia 19 listopada 2025 r. zmieniające ro… | 2025-12-04 | **2026-12-04** | „z dniem 4 grudnia 2026 r.” | 2025-11-24 |
| DU/2025/793 Rozporządzenie Ministra Obrony Narodowej z dnia 2 czerwca 2025 r. zmieniające rozporządzen… | 2026-07-03 | **2025-07-03** | „po upływie 14 dni od dnia ogłoszenia” | 2025-06-18 |
| DU/2025/965 Rozporządzenie Ministra Rolnictwa i Rozwoju Wsi z dnia 9 lipca 2025 r. zmieniające rozporz… | 2025-06-14 | **2026-06-14** | „z dniem 14 czerwca 2026 r.” | 2025-07-22 |
| DU/2013/126 Rozporządzenie Ministra Sprawiedliwości z dnia 16 stycznia 2013 r. w sprawie określenia wz… | 2012-02-22 | **2013-02-12** | „po upływie 14 dni od dnia ogłoszenia” | 2013-01-28 |
| DU/2025/1522 Rozporządzenie Ministra Infrastruktury z dnia 28 października 2025 r. zmieniające rozporzą… | 2025-02-06 | **2026-02-06** | „po upływie 3 miesięcy od dnia ogłoszenia, z wyjątkiem § 1 pkt 2 […] oraz § 2” (te po miesiącu, 6.12.2025) | 2025-11-05 |

Najważniejsze, bo dotyczą aktów, które według ISAP obowiązywały, zanim weszły w życie (albo odwrotnie):

- **DU/2025/1522** (MI, ogłoszone 5.11.2025; dopisane w drugim przeglądzie 2026-12-11): główna część wchodzi
  w życie po 3 miesiącach, czyli 6.02.2026; ISAP: 6.02.2025, dziewięć miesięcy przed podpisaniem rozporządzenia.
  Rok zamieniony jak w DU/2025/965 i DU/2025/1600. Żywe dane z API ELI sprawdzone 11.12.2026.
- **DU/2013/126** (MS, podpisane 16.01.2013, ogłoszone 28.01.2013): „po upływie 14 dni” (12.02.2013), ISAP:
  22.02.2012, prawie rok przed podpisaniem. Akty te pominął pierwszy przegląd, bo mają w ISAP relacje zmian; żadna
  zmiana nie może jednak przenieść wejścia w życie na datę sprzed wydania aktu.
- **DU/2025/965** (MRiRW, zmiana rozporządzenia, ogłoszone 22.07.2025): § 3 „wchodzi w życie z dniem 14 czerwca
  2026 r.”, ISAP: 14.06.2025, czyli data wcześniejsza niż ogłoszenie.
- **DU/2025/1600** (MRiRW, ogłoszone 24.11.2025): „z dniem 4 grudnia 2026 r.”, ISAP: 4.12.2025. Przez rok ISAP
  pokazywał jako obowiązujący akt, który wszedł w życie tydzień temu.
- **DU/2025/793** (MON, ogłoszone 18.06.2025): „po upływie 14 dni od dnia ogłoszenia”, czyli 3.07.2025; ISAP:
  3.07.2026. Odwrotny błąd: przez rok ISAP pokazywał rozporządzenie jako jeszcze niewiążące.
- **DU/2018/968** (MF): „z dniem 13 października 2019 r.”, ISAP: 13.10.2018.
- **DU/2019/1908** (MGMiŻŚ): „z dniem 1 sierpnia 2020 r.”, ISAP: 1.08.2019, przed dniem ogłoszenia (9.10.2019).
- **DU/2014/1705** (KRRiT, lista ważnych wydarzeń sportowych i społecznych): „po upływie 12 miesięcy od dnia
  ogłoszenia” (4.12.2015), ISAP: 4.12.2014.
- **DU/2008/55** (RM): „z dniem ogłoszenia, z mocą od dnia 1 stycznia 2008 r.”, ISAP: 21.01.2007, rok przed
  ogłoszeniem.
- Pozostałe to daty wcześniejsze od dnia ogłoszenia o miesiąc albo późniejsze od właściwych o miesiąc.


### D4-A2. Data wejścia w życie w ELI wcześniejsza, niż wynika z dnia ogłoszenia i przepisu aktu (15)

Przegląd pozostałych niezgodności z lat 2012+ (jeden akt w jednym PDF-ie). Wzięte tylko akty bez nowelizacji
(nic nie mogło przesunąć terminu) i bez przepisu „z mocą od”, w których data z ELI jest wcześniejsza od
wyliczonej o co najmniej 3 dni. Przy różnicy kilku dni błędna może być też data ogłoszenia w ELI; tak czy
inaczej dane ELI są wewnętrznie sprzeczne. Najwyraźniejsze: DU/2024/1618 (ELI 8.02.2024, rozporządzenie
ogłoszone 4.11.2024, wchodzi 8.11.2024), DU/2016/624 (ELI 20.02.2016, ogłoszone 5.05.2016), DU/2022/1176
(ELI 19.05.2022, ogłoszone 2.06.2022). Niezgodności z datą ELI późniejszą od wyliczonej (np. +2 do +24 dni)
i akty nowelizowane (terminy przesuwane, np. rozporządzenia Ministra Cyfryzacji z 2016 r. na 4.06.2018)
zostawiamy bez rozstrzygnięcia.

| akt | ELI entryIntoForce | ogłoszenie (ELI) | wg tekstu aktu | przepis |
|---|---|---|---|---|
| DU/2014/190 Ustawa z dnia 12 grudnia 2013 r. o ratyfikacji Protokołu o przywilejach i immunitetac… | 2014-02-16 | 2014-02-11 | **2014-02-26** | „po upływie 14 dni od dnia ogłoszenia” |
| DU/2016/1969 Rozporządzenie Ministra Rozwoju i Finansów z dnia 1 grudnia 2016 r. w sprawie obrotu … | 2016-12-07 | 2016-12-09 | **2016-12-10** | „z dniem następującym po dniu ogłoszenia” |
| DU/2016/2053 Rozporządzenie Prezesa Rady Ministrów z dnia 8 grudnia 2016 r. w sprawie dokonywania … | 2016-12-12 | 2016-12-16 | **2016-12-24** | „po upływie 7 dni od dnia ogłoszenia” |
| DU/2016/624 Rozporządzenie Ministra Środowiska z dnia 11 kwietnia 2016 r. w sprawie klasyfikacji … | 2016-02-20 | 2016-05-05 | **2016-05-20** | „po upływie 14 dni od dnia ogłoszenia” |
| DU/2018/2279 Rozporządzenie Ministra Energii z dnia 3 grudnia 2018 r. w sprawie obniżenia wielkośc… | 2018-12-04 | 2018-12-06 | **2018-12-07** | „z dniem następującym po dniu ogłoszenia” |
| DU/2019/1639 Rozporządzenie Ministra Środowiska z dnia 27 sierpnia 2019 r. w sprawie stawki opłaty… | 2019-08-29 | 2019-08-29 | **2019-09-01** | „z dniem 1 września 2019 r.” |
| DU/2019/2435 Rozporządzenie Ministra Spraw Wewnętrznych i Administracji z dnia 13 grudnia 2019 r. … | 2019-12-20 | 2019-12-18 | **2020-01-01** | „z dniem 1 stycznia 2020 r.” |
| DU/2022/1176 Rozporządzenie Ministra Spraw Wewnętrznych i Administracji z dnia 18 maja 2022 r. zmi… | 2022-05-19 | 2022-06-02 | **2022-06-03** | „z dniem następującym po dniu ogłoszenia” |
| DU/2023/2043 Rozporządzenie Ministra Obrony Narodowej z dnia 18 września 2023 r. w sprawie sposobu… | 2023-10-13 | 2023-10-01 | **2023-10-16** | „po upływie 14 dni od dnia ogłoszenia” |
| DU/2024/1024 Rozporządzenie Ministra Infrastruktury z dnia 8 lipca 2024 r. zmieniające rozporządze… | 2024-07-09 | 2024-07-11 | **2024-07-12** | „z dniem następującym po dniu ogłoszenia” |
| DU/2024/1618 Rozporządzenie Ministra Przemysłu oraz Ministra Klimatu i Środowiska z dnia 4 listopa… | 2024-02-08 | 2024-11-04 | **2024-11-08** | „po upływie 3 dni od dnia ogłoszenia” |
| DU/2026/1233 Rozporządzenie Ministra Zdrowia z dnia 17 września 2026 r. w sprawie wzoru dokumentu … | 2026-09-18 | 2026-09-22 | **2026-09-23** | „z dniem następującym po dniu ogłoszenia” |
| DU/2016/1890 Rozporządzenie Ministra Rozwoju i Finansów z dnia 22 listopada 2016 r. w sprawie tras prze… | 2016-11-22 | 2016-11-24 | **2016-11-24** | „z dniem ogłoszenia” |
| DU/2016/351 Rozporządzenie Rady Ministrów z dnia 26 lutego 2016 r. w sprawie należności pieniężnych ot… | 2016-03-23 | 2016-03-15 | **2016-03-30** | „po upływie 14 dni od dnia ogłoszenia” |
| DU/2022/2693 Rozporządzenie Ministra Funduszy i Polityki Regionalnej z dnia 11 grudnia 2022 r. w sprawi… | 2023-01-01 | 2022-12-21 | **2023-01-05** | „po upływie 14 dni od dnia ogłoszenia” |

Trzy ostatnie wiersze dopisano w drugim przeglądzie (2026-12-11). To akty z tekstem jednolitym, więc pierwszy
przegląd je pominął. Późniejsza zmiana nie przyspiesza jednak wejścia w życie aktu pierwotnego, a dzień ogłoszenia
potwierdza nagłówek każdego PDF-u. DU/2016/1890 według ISAP obowiązywał od dnia podpisania, dwa dni przed
ogłoszeniem. DU/2020/322 wyjaśnione: art. 30 specustawy COVID (DU/2020/374) nadał art. 20 brzmienie „wchodzi w życie z dniem
15 marca 2020 r.”, więc data ELI jest poprawna (fałszywa flaga). Nierozstrzygnięte: DU/2018/431 (różnica 2 dni).

## D4-B. ISAP: „obowiązujący”, a według relacji samego ISAP akt uznano za uchylony (73 sprzeczności)

ELI ma dla aktu A relację „Akty uznane za uchylone: B”, a B ma status „obowiązujący” i nie ma daty uchylenia.
73 takie pary, wszystkie potwierdzone w żywym API.

- **DU/2001/624** (MEN, ramowe statuty publicznego przedszkola oraz publicznych szkół, podstawa: art. 60 ust. 2
  ustawy o systemie oświaty). Art. 5 ustawy z 30.08.2013 (DU/2013/1265) w brzmieniu nadanym ustawą
  z 29.12.2015 (DU/2016/35, art. 3): „Dotychczasowe przepisy wykonawcze wydane na podstawie art. 60 ust. 2 […]
  zachowują moc do dnia 1 września 2019 r.” Rozporządzenie straciło więc moc najpóźniej 1.09.2019. ISAP:
  „obowiązujący”. Nasz D1 nie wziął go do przeglądu ręcznego, bo triage D1 objął akty od 2005 r.
- **DU/2020/698** (MC, wzory dokumentów z zakresu rejestracji stanu cywilnego). Przypis 2 do rozporządzenia,
  które je zastąpiło (DU/2023/1023): poprzednie „traci moc z dniem określonym w komunikacie wydanym na
  podstawie art. 6a ustawy z dnia 14 października 2021 r.”, a następca według ELI obowiązuje od 15.02.2024.
  ISAP: poprzednie nadal „obowiązujący”.
- **66 rozporządzeń o szczegółowym zakresie działania ministrów** (1982–2017), np. DU/2015/1927 → DU/2017/2313.
  Kolejne rozporządzenie dla tego samego urzędu ISAP wiąże relacją „uznane za uchylone”, ale status starego
  zostaje „obowiązujący”. Teksty następców nie wspominają poprzedników, więc to redakcyjna relacja ISAP;
  wewnętrzna sprzeczność danych, bez skutków praktycznych.
- **Nierozstrzygnięte:** DU/2019/400 i DU/2021/1831 (warstwa elektroniczna dowodu osobistego). Następca
  (DU/2025/267) i utrata mocy poprzednika zależą od komunikatu z art. 75 ust. 1 pkt 3 ustawy o aplikacji
  mObywatel; ELI nie ma daty wejścia w życie następcy. Relacja „uznane za uchylone” może być przedwczesna.
- **Pominięte:** 3 akty jednorazowe (zarządzenia wyborów z lat 1997–2000).

## Obserwacje (nie liczymy jako wady)

- **Akty uchylone, zanim weszły w życie** (12, `C7`): m.in. ustawa z 20.07.2001 o świadczeniu dla cywilnych
  ofiar wojny (wejście 1.01.2005, uchylenie 31.12.2004), nowelizacja ustawy o kształtowaniu ustroju rolnego
  z 5.08.2015 (wejście 1.05.2016, uchylenie 30.04.2016), pięć rozporządzeń Ministra Cyfryzacji z 2016 r. (wejście
  4.06.2018, uznane za uchylone 13.11.2017), DU/2022/76 MON (wejście 1.05.2022, utrata podstawy 23.04.2022 przez
  ustawę o obronie Ojczyzny). To fakty legislacyjne (akty martwe od urodzenia), nie błędy metadanych.
- **Status „uchylony”, a `inForce`=IN_FORCE** (3 ustawy): ustawa o kulturze fizycznej z 1996 r. uchylona
  „z wyjątkiem art. 43” (ustawa o sporcie, art. 93), więc częściowo obowiązuje; Prawo bankowe z 1989 r.
  i ustawa o restrukturyzacji banków spółdzielczych z 1994 r. najpewniej z tego samego powodu. Niezgodność pól,
  nie dowód błędu.
- **„Uznany za uchylony” bez daty** (6 aktów) i 1 artefakt (Konstytucja z 1921 r. uchylona aktem „bez statusu”).
- **Dalsza praca:** ok. 330 pozostałych niezgodności dat z `d4_entry_flags.jsonl` nie zostało przejrzanych.
  Wymagają rozdzielenia zeszytów wieloaktowych sprzed 2012 r. i sprawdzenia nowelizacji przesuwających terminy.
