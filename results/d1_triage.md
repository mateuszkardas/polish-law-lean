# D1: triage zarzutów „wszystkie podstawy martwe” (M6)

Wejście: zarzuty D1 (`lean/PlLaw/D1/C*.lean`, `faults_eq`) dla rozporządzeń od 2005 r., bez aktów
jednorazowych, zmieniających i wierszy M1 `isap_differs`: 64 rozporządzenia. Narzędzie:
`tools/d1_fault_triage.py` → `data/flags/d1_triage.jsonl`. Dla każdej podstawy szuka aktu, który ją uchylił
(ELI: „Akty uchylające”/„Uchylenia wynikające z” dla martwej ustawy, „Akty zmieniające” dla uchylonej jednostki),
a w nim klauzuli „zachowują moc”/„przepisy wykonawcze wydane na podstawie” obejmującej artykuł podstawy.
Wynik maszynowy (wersja 2): 34 `transitional`, 5 `deemed`, 25 `nothing_found`. To tylko wskazówki: poniżej
są wyłącznie przypadki przeczytane.

**Bilans po przeczytaniu wszystkich 64:** 22 zombie ISAP (A), 24 fałszywe zarzuty D1 z przepisem utrzymującym
(B), 17 jednorazowych lub wykonanych, 1 artefakt parsera.

Statusy ISAP sprawdzone przez API ELI 10.12.2026.

## A. Rozporządzenia, które utraciły moc, a ISAP pokazuje je jako obowiązujące

### A1. DU/2018/259: rozporządzenie, które obowiązywało 3 dni (i delegacja, która obowiązywała 5 dni)

- Ustawa z 9 listopada 2017 r. (Dz.U. 2018 poz. 106, ogł. 12.01.2018, w życie 27.01.2018; zmiana
  ustawy o BOR): dodaje do ustawy o Biurze Ochrony Rządu art. 23a (przenoszenie funkcjonariuszy Policji, SG
  i PSP do służby w BOR); ust. 5 to delegacja dla MSWiA.
- Rozporządzenie MSWiA z 26.01.2018 (Dz.U. 2018 poz. 259) „na podstawie art. 23a ust. 5 ustawy … o Biurze
  Ochrony Rządu”, w życie 29.01.2018.
- Ustawa z 8 grudnia 2017 r. o Służbie Ochrony Państwa (Dz.U. 2018 poz. 138), art. 391: traci moc ustawa
  o BOR (cytowana razem z „poz. 106”, czyli ze zmianą dodającą art. 23a), art. 392: w życie 1.02.2018.
- Art. 389 ustawy o SOP utrzymuje w mocy przepisy wykonawcze wydane na podstawie ok. 30 przepisów ustawy
  o BOR, ale art. 23a w ogóle w tej ustawie nie występuje (0 wystąpień „23a” w całym tekście).
  Odpowiednik materialny to art. 70 ustawy o SOP z własną delegacją w ust. 6.

Skutek: art. 23a obowiązywał od 27 do 31 stycznia 2018 r., a rozporządzenie wydane na jego podstawie od 29 do
31 stycznia 2018 r. Nowelizację dodającą art. 23a uchwalono miesiąc przed ustawą, która uchyliła całą ustawę
o BOR. Obie ogłoszono w styczniu 2018 r., z odstępem 5 dni. ISAP: status „obowiązujący”.

### A2. DU/2018/287: wydane w ostatnim dniu ustawy o BOR

Rozporządzenie MSWiA z 31.01.2018 (wzór umundurowania i odznak, podstawa art. 128 ust. 6 ustawy o BOR) weszło
w życie 31.01.2018, dzień przed uchyleniem ustawy o BOR. Art. 389 ust. 1 ustawy o SOP utrzymał je do czasu
wydania nowych przepisów, „jednak nie dłużej niż przez okres 12 miesięcy od dnia wejścia w życie niniejszej
ustawy”, czyli najpóźniej do 1.02.2019. ISAP: „obowiązujący”.

### A3. DU/2007/1437: wynagradzanie egzaminatorów WORD

Podstawa: art. 121 pkt 2 Prawa o ruchu drogowym, uchylony przez art. 1 pkt 2 ustawy z 4.11.2022
(Dz.U. 2022 poz. 2589, w życie 1.01.2023). Warunki wynagradzania określa teraz sejmik w uchwale (art. 121a).
Art. 5 tej ustawy: do czasu uchwały „stosuje się dotychczasowe przepisy wykonawcze wydane na podstawie
art. 121 pkt 2 …, nie dłużej jednak niż przez 6 miesięcy od dnia wejścia w życie niniejszej ustawy”, czyli
najpóźniej do 30.06.2023. ISAP: „obowiązujący”.

### A4. DU/2015/888: dane o obrocie hurtowym produktami leczniczymi

Podstawa: art. 78 ust. 3 Prawa farmaceutycznego. Ustawa z 9.04.2015 (Dz.U. 2015 poz. 788), art. 1 pkt 6 lit. b,
uchyla ust. 3 z dniem 1.01.2017 (art. 10 pkt 4). Art. 5 utrzymuje akty wykonawcze z art. 78 ust. 3 „nie dłużej niż
do dnia 31 grudnia 2016 r.”. Rozporządzenie wydano 16.06.2015 (w życie 11.07.2015), już po ogłoszeniu ustawy
uchylającej (11.06.2015), a więc na okres przejściowy. Od 1.01.2017 nie ma podstawy. ISAP: „obowiązujący”.

### A5. Uchylona jednostka podstawy, bez przepisu utrzymującego (przeczytane 10.12.2026)

W każdym wierszu: rozporządzenie, jego podstawa, akt i przepis, który ją uchylił, data skutku. W akcie
uchylającym nie ma klauzuli utrzymującej przepisy wykonawcze z tej jednostki. Przeszukano „zachowują moc”,
„stosuje się dotychczasowe”, „dotychczasowe przepisy wykonawcze”, także po złączeniu przenośni. ISAP pokazuje
każde z tych rozporządzeń jako obowiązujące.

| rozporządzenie | podstawa | uchylona przez | od | uwagi |
|---|---|---|---|---|
| DU/2006/1374 (świadectwo przejęcia owoców i warzyw) | art. 19 ust. 2 pkt 9 ustawy o organizacji rynków owoców i warzyw | Dz.U. 2015 poz. 1419, art. 5 („uchyla się pkt 7a, 9 i 10”) | 3.10.2015 | art. 21 tej ustawy utrzymuje tylko pkt 2, 11, 14, 19 |
| DU/2011/611 (protokół kontroli, owoce i warzywa) | ta sama ustawa, art. 19 ust. 2 pkt 10 | jw. | 3.10.2015 | jw. |
| DU/2008/1540 (przepływ informacji, kontrola wyrobów) | art. 39b ust. 3 ustawy o systemie oceny zgodności | Dz.U. 2016 poz. 542, art. 102 pkt 7 („uchyla się art. 39a i art. 39b”) | 20.04.2016 | |
| DU/2010/794 (egzamin i świadectwo zawodowe, gry hazardowe) | art. 25 ust. 8 ustawy o grach hazardowych | Dz.U. 2017 poz. 88 („uchyla się art. 25 i art. 26”) | 1.04.2017 | art. 11 utrzymuje inne delegacje, nie art. 25; art. 4 ust. 1: świadectwa dla osób, które zdały egzamin wcześniej, „wydaje się na zasadach dotychczasowych” (możliwe dalsze stosowanie w tym zakresie) |
| DU/2007/1509 (wojewódzka i centralna baza informacji o korzystaniu ze środowiska) | art. 286a ust. 8 POŚ | Dz.U. 2019 poz. 1501, art. 6 („uchyla się art. 286a i art. 287”) | 24.08.2019 | Prawo wodne zmieniło art. 286a, ale ust. 8 zostawiło |
| DU/2010/730 (dyrektorzy UŻŚ właściwi do pomiaru statku) | art. 9 ust. 2b ustawy o żegludze śródlądowej | Dz.U. 2018 poz. 1694, art. 1 („uchyla się ust. 2a i 2b”) | 1.10.2018 | pomiar przeszedł do art. 9 ust. 2 pkt 2a |
| DU/2013/436 (wzór wniosku o raport z udostępnienia danych w SIM) | art. 34 ust. 3 ustawy o systemie informacji w ochronie zdrowia | Dz.U. 2018 poz. 1515, art. 1 („uchyla się ust. 2 i 3”) | 23.08.2018 | raport przez IKP (nowy ust. 1) |
| DU/2018/1790 (zasób informacyjny centralnego repozytorium) | art. 9a ust. 3 i 4 ustawy o dostępie do informacji publicznej | Dz.U. 2021 poz. 1641, art. 50 („uchyla się art. 9a–9e”) | 8.12.2021 | |
| DU/2020/1744 (wzór zgłoszenia wierzytelności) | art. 239 ust. 4 Prawa upadłościowego | Dz.U. 2019 poz. 55 (KRZ), art. 19 pkt 35 („uchyla się art. 239”), termin ogólny przesunięty | 1.12.2021 | wydane w 2020 r. na okres do startu KRZ |
| DU/2023/34 (kody ECRIS) | art. 12a ust. 2 ustawy o KRK | Dz.U. 2026 poz. 421, art. 1 pkt 11 („uchyla się art. 12a”), termin ogólny 14 dni | 14.04.2026 | |
| DU/2021/87 (wzór informacji o podatnikach, spółki jawne) | art. 1 ust. 6 CIT | Dz.U. 2021 poz. 2105, art. 2 pkt 1 lit. c („uchyla się ust. 6”). Lit. c dopisała do tej nowelizacji przed jej wejściem w życie ustawa z 9.12.2021 (Dz.U. 2021 poz. 2427, art. 2 pkt 2 lit. a) | 1.01.2022 | w oryginalnym tekście poz. 2105 lit. c nie ma, a przypis t.j. Dz.U. 2022 poz. 2587 wskazuje „art. 2 pkt 1 lit. c”; art. 1 ust. 3 pkt 1a lit. a nadal każe składać informację „według ustalonego wzoru”, w korpusie nie ma nowego rozporządzenia (pytanie otwarte: może e-formularz na innej podstawie) |
| DU/2020/422 (finansowanie świadczeń COVID-19 z budżetu państwa) | art. 9 ust. 5 ustawy covidowej (Dz.U. 2020 poz. 374) | wygaśnięcie z mocy art. 36 ust. 3: art. 9 „traci moc po upływie 365 dni od dnia wejścia w życie niniejszej ustawy” (brzmienie z t.j. Dz.U. 2024 poz. 340) | marzec 2021 | przepis epizodyczny, t.j. pokazuje „Art. 9. (utracił moc)” |
| DU/2007/606 (Ośrodek Readaptacyjno-Rehabilitacyjny w Konstancinie-Jeziornie) | art. 36 ustawy o zakładach opieki zdrowotnej | Dz.U. 2011 nr 112 poz. 654, art. 220 pkt 1 (ustawa o ZOZ traci moc) | 1.07.2011 | art. 219 utrzymuje akty z art. 9, 10, 13, 17, 21a, 25a, 44a, 66, 69, nie z art. 36 |
| DU/2018/1888, DU/2018/368 (BNW: kontrola operacyjna, czynności operacyjno-rozpoznawcze) | art. 11n ust. 28 i art. 11o ust. 11 ustawy o szczególnych formach sprawowania nadzoru przez MSW | Dz.U. 2026 poz. 1281, art. 3 („uchyla się art. 11n i art. 11o”) | 31.10.2026 | świeże, ISAP może jeszcze nadrobić |

### A6. Rozporządzenia wyborcze zastąpione na podstawie Kodeksu wyborczego

Przepisy wprowadzające Kodeks wyborczy (Dz.U. 2011 nr 21 poz. 113), art. 15: „Przepisy wykonawcze wydane na
podstawie przepisów ustaw uchylanych w art. 10 zachowują moc do dnia wejścia w życie przepisów wykonawczych
wydanych na podstawie przepisów ustawy, o której mowa w art. 1”. Następcy zostali wydani, więc stare
rozporządzenia straciły moc z dniem ich wejścia w życie. ISAP pokazuje wszystkie trzy jako obowiązujące.

| rozporządzenie | podstawa | następca (podstawa w Kodeksie) | utrata mocy |
|---|---|---|---|
| DU/2010/1146 (akt pełnomocnictwa, wybory samorządowe) | art. 40h ordynacji samorządowej z 1998 r. | DU/2011/936 (art. 61), obejmuje m.in. wybory do organów JST | 1.08.2011 |
| DU/2011/88 (konsul, ochrona lokalu w czasie przerwy) | art. 117a ust. 9 pkt 3 ordynacji do PE | DU/2015/292 (art. 47 § 9) | 11.03.2015 |
| DU/2010/1267 (kapitan statku, ochrona lokalu) | art. 117a ust. 9 pkt 2 ordynacji do PE | DU/2015/576 (art. 47 § 8) | 6.05.2015 |

Ocena: A2–A6 to błędy metadanych ISAP (rozporządzenie przestało obowiązywać z mocy ustawy, a status tego nie
odnotowuje), a nie wady legislacyjne. A1 to dodatkowo przypadek koordynacji dwóch równolegle uchwalanych ustaw.
Delegacja dodana do ustawy, która za 5 dni traci moc, i rozporządzenie bez przepisu utrzymującego, przy
istniejącym odpowiedniku w nowej ustawie, to znalezisko do raportu. Nie twierdzimy, że jest nieznane.

## B. Fałszywe zarzuty D1: podstawa uchylona, ale rozporządzenie utrzymane przepisem przejściowym

Te przepisy przejściowe umknęły automatycznemu źródłowi `data/d1_transitional_auto.jsonl`. Do uzupełnienia
w generatorze D1.

- Ustawa o ochronie roślin przed agrofagami (Dz.U. 2020 poz. 424), art. 83 ust. 1: przepisy wydane na
  podstawie ustawy o ochronie roślin z 2003 r. zachowują moc:
  - pkt 1 (art. 10 ust. 1, art. 20 ust. 1–3, …): do nowych rozporządzeń z art. 81, najpóźniej do 14.12.2029;
  - pkt 2 (art. 15 ust. 3, 4 i 6, art. 18 ust. 6e, art. 20 ust. 4, art. 36 ust. 3 i 6, …): do 14.12.2029.

  Dotyczy 10 rozporządzeń: DU/2005/1118, 2005/361, 2008/910, 2012/1040, 2013/1331, 2013/97, 2014/350, 2014/919,
  2017/1604, 2019/1828. Do kalendarza D7: wygasną najpóźniej 14.12.2029.
- Ustawa o wyrobach medycznych (Dz.U. 2022 poz. 974), art. 146 pkt 1: przepisy wydane na podstawie art. 20
  ust. 2 i art. 23 ust. 2–4 ustawy z 2010 r. zachowują moc do 26.05.2040 r. Dotyczy DU/2010/1416, 2011/75,
  2011/76 i 2016/211. Art. 146 pkt 3: przepisy z art. 41 ust. 4 zachowują moc do 26.05.2030 r. (DU/2016/209).
  ISAP wpisuje je wszystkie do „Akty uznane za uchylone” z datami 2040-05-26 i 2030-05-26. Przyszła data w tym polu oznacza utrzymanie w mocy, nie uchylenie; D1 ma ją tak czytać.

- Przepisy wprowadzające Prawo oświatowe (Dz.U. 2017 poz. 60), art. 363: przepisy wykonawcze wydane na
  podstawie m.in. art. 22 ust. 2 pkt 1, 2 lit. a i b, 2a, 5, 11, art. 24 ust. 1, art. 29, art. 36 ust. 3 oraz
  art. 94a ust. 6 ustawy o systemie oświaty „zachowują moc do czasu zakończenia kształcenia odpowiednio
  w dotychczasowym gimnazjum, trzyletnim liceum ogólnokształcącym, czteroletnim technikum, […] dotychczasowej
  szkole policealnej i szkole specjalnej przysposabiającej do pracy, a także w dotychczasowych szkołach
  artystycznych”. Dotyczy 8 rozporządzeń MEN: DU/2009/1436, 2010/322, 2012/184, 2012/977, 2013/532, 2014/1170,
  2016/1453 i 2016/2094. Termin zależy od zdarzenia faktycznego (wygaszenie ostatniego oddziału dawnego typu),
  więc z tekstów nie da się go ustalić. Prawdopodobnie już minął, ale tego nie rozstrzygamy. Zarzut D1 jest
  fałszywy: utrzymanie istnieje.
- Ustawa o nadzorze nad ogólnym bezpieczeństwem produktów (Dz.U. 2025 poz. 1826, w życie 3.01.2026), art. 97:
  przepisy wykonawcze z art. 9 i art. 28 ust. 2 ustawy z 2003 r. „zachowują moc, jednak niedłużej niż przez
  okres 24 miesięcy”. Dotyczy DU/2012/852 (środki wobec noży bijakowych). Do kalendarza D7: najpóźniej
  do 3.01.2028.

## C. Domknięcie

- Artefakt parsera: DU/2006/1383. Preambuła mówi „art. 147m pkt 5” ustawy o SG, a D1 rozbił to na „art. 147 m”
  i porównał z art. 147, który jest „(uchylony)”. Art. 147m istnieje (t.j. Dz.U. 2026 poz. 367): to delegacja
  dla RM w sprawie kontyngentów. Do poprawki w parserze cytatów.
- DU/2010/1186 jest jednorazowe: współczynnik za rok gospodarczy 2008/2009.
- Jednorazowe i wykonane, bez znaczenia dla raportu: wyborcze (DU/2005/1382, 2005/1466, 2007/1233, 2009/583,
  2010/430), spisowe (2009/1506, 2009/1582, 2010/437), budżetowe na rok (2005/183, 2005/2082, 2005/293, 2005/57,
  2007/188, 2019/1216), przekształcenia i połączenia (2005/207, 2007/1417).
- Narzędzie: `tools/d1_repeal_locate.py REG…` wskazuje akt zmieniający i polecenie „uchyla się”/„otrzymuje
  brzmienie” dla jednostki podstawy oraz klauzule przejściowe z tym artykułem.
