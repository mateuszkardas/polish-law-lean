# D9: wady ustaw wskazane przez sądy (orzecznictwo SAOS)

Stan: 2026-12-12 wieczór, partia 5 (NSA/WSA, KIO, sądy powszechne z JuDDGES) 13.12.2026. Każda pozycja poniżej jest przeczytana: fragment uzasadnienia, w którym sąd mówi o wadzie,
oraz obecne brzmienie przepisu (tekst jednolity Sejmu w `data/cache/d6text` albo `vendor/poland-law`). Sąd nie jest
tu „odkrywcą” w sensie pierwszeństwa: często powtarza doktrynę. Liczy się to, że wada została opisana w orzeczeniu,
a przepis do dziś ma to samo brzmienie.

## Metoda

1. **Źródło:** SAOS (saos.org.pl), publiczne API. Dane: sądy powszechne do 12.2026 (~477 tys. orzeczeń), SN do 2016,
   TK do 2015, KIO do 2018. Brak sądów administracyjnych (CBOSA blokuje wyszukiwarkę w robots.txt), więc ta część
   orzecznictwa jest poza zasięgiem.
2. **Kandydaci:** wyszukiwanie pełnotekstowe 31 fraz o błędach ustawodawcy („błąd legislacyjny”, „niedopatrzenie
   ustawodawcy”, „niekonsekwencja ustawodawcy”, „luka prawna”, „błędne odesłanie”, „lapsus” …; SAOS sam odmienia
   słowa) → 6446 orzeczeń; drugi zestaw 14 fraz („ustawodawca nie dostosował”, „nieistniejący przepis”, „antynomia” …).
   Narzędzia: `tools/saos.py`, `tools/d9_mine.py`.
3. **Triage:** SubQ Snap (wtedy darmowy) ocenił fragmenty wokół fraz w 6337 orzeczeniach: czy sąd stwierdza wadę
   konkretnego przepisu ustawy (a nie tylko wykłada przepis niejasny) i czy go nazywa. 1232 orzeczenia przeszły dalej
   (740 luk, 114 odesłań, 71 sprzeczności, 48 sformułowań).
4. **Ekstrakcja:** SubQ Savant przeczytał fragmenty 1232 orzeczeń w pakietach i wypisał 676 zarzutów (ustawa,
   jednostka, wada, cytat z sądu). Koszt ok. 0,40 $.
5. **Weryfikacja z obecnym tekstem:** zarzuty o pewności ≥ 0,5 dopasowano do ustaw obowiązujących (lista ELI),
   scalono po artykule (311 pozycji w 100 ustawach) i Savant porównał każdy z całym aktualnym tekstem ustawy
   (`tools/d9_verify.py`): aktualna 149, usunięta 85, uchylona 28, nie do ustalenia 44, wady nie było 5.
   Koszt ok. 1,10 $.
6. **Lektura:** czytam pozycje „aktualna”, najpierw błędy tekstu (odesłania, sprzeczności, terminologia), potem luki.
   Podgląd: `uv run --no-project python tools/d9_show.py <ELI> "art. N"`.

Pilotaż odwrotny (czy sądy trafiły na nasze wady D6): dla 153 pozycji D6 wyszukano orzeczenia powołujące ten sam
artykuł tej samej ustawy (`tools/d9_pilot.py`, `results/d9_pilot.jsonl`). 41 pozycji ma takie orzeczenia, ale Snap
nie znalazł żadnego, w którym sąd omawia opisaną przez nas wadę. Jedyny ślad: #139 (zob. dopisek w d6_findings).
Wiele pozycji D6 dotyczy przepisów z lat 2024–2026, do których orzeczeń jeszcze nie ma.

## Pozycje

### D9 #1. Ustawa o kredycie konsumenckim (DU/2011/715) art. 5 pkt 13: definicja umowy o kredyt zawieranej na odległość odsyła do „ustawy z dnia 2 marca 2000 r. o ochronie niektórych praw konsumentów oraz o odpowiedzialności za szkodę wyrządzoną przez produkt niebezpieczny”, uchylonej z dniem 25.12.2014 (zastąpiła ją ustawa o prawach konsumenta)

Sąd Rejonowy Szczecin-Centrum, 5.02.2024, III C 352/23 (SAOS 505340): „W art 5 pkt 13 u.k.k. występuje nieaktualne
odesłanie do ustawy o ochronie niektórych praw konsumentów, gdyż ta została uchylona z dniem 25 grudnia 2014 roku.
Stąd też w drodze wykładni dynamicznej należy uznać, że de lege lata powołany przepis odsyła do obecnie obowiązującej
ustawy z dnia 30 maja 2014 roku o prawach konsumenta”. Obecny tekst jednolity: brzmienie bez zmian (odesłanie
z przypisem o utracie mocy).

### D9 #2. Ustawa o Agencji Restrukturyzacji i Modernizacji Rolnictwa (DU/2008/634) art. 40 ust. 1 zdanie drugie: „Przepisu art. 239 ustawy z dnia 30 czerwca 2005 r. o finansach publicznych … nie stosuje się”, a ustawa z 2005 r. nie obowiązuje od 1.01.2010

Sąd Apelacyjny w Warszawie, 30.10.2014, I ACa 268/13 (SAOS 148045): nie można przyjąć, że „w miejsce art. 239
u.f.p.2005” wchodzi art. 49 nowej ustawy o finansach publicznych albo art. 104 przepisów wprowadzających, bo
„przepisy znacząco różnią się między sobą … ustawodawca przeoczył konieczność dokonania odpowiedniej korekty”.
Skutek praktyczny w tej sprawie: zakres uprawnienia Agencji do posiadania udziałów w spółkach rynków hurtowych.
Obecne brzmienie art. 40 ust. 1: to samo martwe wyłączenie.

### D9 #3. Ustawa o przeciwdziałaniu zagrożeniom przestępczością na tle seksualnym (DU/2016/862) art. 29 i 30: art. 29 nakazuje wpisać do Rejestru osoby skazane prawomocnie przed wejściem ustawy w życie, a art. 30 zdanie pierwsze stanowi, że do czynów popełnionych przed jej wejściem w życie „nie stosuje się przepisów niniejszej ustawy”

Sąd Apelacyjny w Krakowie, 20.06.2018, II AKz 201/18 (SAOS 346886): „wyraźna niekonsekwencja ustawodawcy, który
ustanowił dwa bezpośrednio po sobie następujące przepisy o treści nie dającej się ze sobą pogodzić”; sąd dodaje
wątpliwość co do zgodności z art. 2 Konstytucji (zakaz wstecznego działania). Art. 29 da się czytać jako wyjątek od
art. 30, ale ustawa tego nie mówi; brzmienie obu przepisów bez zmian.

### D9 #4. Kodeks pracy art. 291 § 2¹: roszczenie pracodawcy z art. 61¹ (odszkodowanie za nieuzasadnione rozwiązanie umowy bez wypowiedzenia przez pracownika) przedawnia się według § 2, czyli „z upływem 1 roku od dnia, w którym pracodawca powziął wiadomość o wyrządzeniu przez pracownika szkody”, choć art. 61¹ nie wymaga szkody

Sąd Rejonowy dla Warszawy Pragi-Południe, 8.02.2016, VI P 558/14 (SAOS 249741): „Regulacja ta wskazuje na termin
dowiedzenia się o szkodzie, należy jednak uznać, iż jest to niedopatrzenie ustawodawcy, który nie usunął przesłanki
zaistnienia szkody z przepisu dotyczącego przedawnienia, usunął ją zaś z samego przepisu dotyczącego odszkodowania”;
sąd liczy rok od wręczenia oświadczenia pracownika. Tekst jednolity Dz.U. 2026 poz. 1245: art. 61¹ „przysługuje
roszczenie o odszkodowanie” (bez szkody), § 2¹ bez zmian.

### D9 #5. (drobne) Karta Nauczyciela art. 88 ust. 1: wcześniejsza emerytura nauczycielska wymaga „trzydziestoletniego okresu zatrudnienia”, a przepisy emerytalne od 15.11.1991 posługują się „okresem ubezpieczenia” (okresy składkowe i nieskładkowe)

Sąd Okręgowy w Szczecinie, 18.02.2019, VI U 2102/18 (SAOS 371286): „pojęcie »okresu zatrudnienia« nie funkcjonuje
w obowiązującej aktualnie ustawie o emeryturach i rentach z FUS … Jego pozostawienie w uchwalonej w roku 1982 Karcie
Nauczyciela jest więc niestety przejawem niedopatrzenia ustawodawcy”. Obecne brzmienie art. 88 ust. 1: nadal
„okres zatrudnienia”.

### D9 #6. (drobne) Ustawa o rozwiązywaniu sporów zbiorowych (DU/1991/236) art. 20 ust. 1: strajk zakładowy wymaga udziału w głosowaniu „co najmniej 50 % pracowników zakładu pracy”, a pojęcie „zakład pracy” zniknęło z Kodeksu pracy 2.06.1996 (zastąpił je „pracodawca”, którego ta sama ustawa też używa)

Sąd Apelacyjny w Gdańsku, 16.10.2012, I ACa 540/12 (SAOS 4738): „Pomimo zmiany art. 3 k.p. ustawodawca nie dokonał
zmiany pojęcia użytego w art. 20 ustawy o rozwiązywaniu sporów zbiorowych”; ponieważ ustawa używa obu pojęć, sąd
uznaje, że muszą mieć różne znaczenie, i wykłada „zakład pracy” samodzielnie. Brzmienie art. 20 ust. 1 bez zmian.

### D9 #7. (drobne) Ustawa o przeciwdziałaniu nieuczciwym praktykom rynkowym (DU/2007/1206) art. 12 ust. 1 pkt 4: konsument „może żądać: … naprawienia wyrządzonej szkody na zasadach ogólnych, w szczególności żądania unieważnienia umowy”

Sąd Rejonowy dla Warszawy-Mokotowa, 25.05.2017, I C 3130/13 (SAOS 292902): przepis „został sformułowany błędnie pod
względem językowym, gdyż pozwala »żądać żądania«”, co sąd (za doktryną) traktuje jako lapsus; Sąd Okręgowy
w Warszawie, 24.10.2018, XXV C 1568/17, mówi o „luce prawnej” powstałej przez konstrukcję tego przepisu. Brzmienie
bez zmian (dodano tylko pkt 3a).

### D9 #8. Ustawa o uznaniu za nieważne orzeczeń wydanych wobec osób represjonowanych za działalność na rzecz niepodległego bytu Państwa Polskiego (DU/1991/149) art. 8a ust. 1: odszkodowanie przysługuje osobie, która „w okresie od dnia 1 listopada 1982 r. do dnia 28 lutego 1983 r. pełniła czynną służbę wojskową”, do której powołano ją za działalność niepodległościową; daty odpowiadają tylko ćwiczeniom rezerwy w obozach specjalnych, a nie zasadniczej służbie powołanych w tym samym trybie

Sąd Apelacyjny we Wrocławiu, 25.07.2024, II AKa 194/24 (SAOS 500613): ustawodawca objął przepisem także poborowych
powołanych do dwuletniej zasadniczej służby, ale „Niekonsekwentnie jednak w przepisie pozostawiono zapis o pełnieniu
tej służby w okresie od 1 listopada 1982 r. do 28 lutego 1983 r., który odpowiadał wyłącznie dacie, w jakiej swoją
służbę odbyli powołani do ćwiczeń … Niekonsekwencja ustawodawcy miała zatem charakter niezamierzony”. Obecne
brzmienie art. 8a ust. 1: te same daty.

### D9 #9. Ustawa o emeryturach pomostowych (DU/2008/1656) art. 21 ust. 1 i 2: rekompensata przysługuje za co najmniej 15 lat pracy w szczególnych warunkach przed 2009 r. (ust. 1), ale „nie przysługuje osobie, która ma ustalone decyzją prawomocną prawo do emerytury na podstawie przepisów ustawy o emeryturach i rentach z FUS lub przepisów odrębnych” (ust. 2)

Sąd Okręgowy w Gliwicach, 29.08.2025, VIII U 86/25 (SAOS 534863): uznanie, że ust. 2 obejmuje także emeryturę
z powszechnego wieku, „prowadziłoby do uznania, że art. 21 ust. 1 jest przepisem martwym, gdyż brak byłoby kategorii
osób spełniających kryteria”; sąd czyta ust. 2 jako dotyczący tylko emerytury wcześniejszej. Brzmienie bez zmian.
Nie sprawdzaliśmy, czy ta wykładnia przeważa w orzecznictwie (spór o rekompensaty jest liczny); pozycja opisuje
napięcie w tekście, które sąd musiał usuwać wykładnią celowościową.

### D9 #10. Ustawa o zachowaniu narodowego charakteru strategicznych zasobów naturalnych kraju (DU/2001/1051) art. 7: roszczenia byłych właścicieli z tytułu utraty własności zasobów z art. 1 (m.in. lasów) „zaspokojone zostaną w formie rekompensat … na podstawie odrębnych przepisów”, a takich przepisów nie uchwalono przez 25 lat

Sąd Rejonowy dla Warszawy-Śródmieścia, 18.02.2014, I C 21/13 (SAOS 144890), za NSA (I OSK 935/09, I OSK 718/10) i SN
(I CSK 547/11, teza 2: art. 7 „w obecnym jego kształcie nie stanowi samoistnej podstawy prawnej przyznania
świadczenia, skoro odsyła on do odrębnych przepisów”): przepis jest blankietowy, a skoro nie zawiera delegacji do
rozporządzenia, „odrębne przepisy” muszą mieć rangę ustawy. Wśród ustaw obowiązujących (listy ELI, stan 12.2026) nie
ma ustawy wykonującej art. 7 (ustawy o rekompensatach dotyczą mienia zabużańskiego i decyzji warszawskich).
Obecne brzmienie art. 7 bez zmian. Opisujemy stan tekstu: przepis zapowiada świadczenie, które w obecnym stanie prawa
nie ma podstawy do wypłaty; nie oceniamy, czy i jak takie roszczenia powinny być uregulowane.

### D9 #11. (drobne) Ustawa o własności lokali (DU/1994/388) art. 25 ust. 1a wobec art. 23 ust. 1: uchwała wspólnoty „może być wynikiem głosów oddanych częściowo na zebraniu, częściowo w drodze indywidualnego ich zbierania” (art. 23 ust. 1), a termin 6 tygodni na zaskarżenie biegnie tylko „od dnia podjęcia uchwały na zebraniu” albo „od dnia powiadomienia … o treści uchwały podjętej w trybie indywidualnego zbierania głosów”; dla trybu mieszanego początku terminu nie ma

Sąd Okręgowy w Toruniu, 12.03.2019, I C 1125/18 (SAOS 374929), za Sądem Apelacyjnym w Krakowie (14.02.2017,
I ACa 1289/16): „ustawodawca w art. 25 ust. 1a … nie przewidział rozpoczęcia biegu 6-tygodniowego terminu dla uchwał
podejmowanych w trybie mieszanym … mamy do czynienia z luką w prawie, która powinna być usunięta w drodze analogii”;
tak samo Sąd Okręgowy w Piotrkowie Trybunalskim (5.04.2018, I C 742/17) i dwa inne orzeczenia w zbiorze. Brzmienie
obu przepisów bez zmian.

### D9 #12. (drobne, przepis wygasły w praktyce) Ustawa covidowa (DU/2020/374) art. 15zs² ust. 2 i 3 wobec ust. 8: wnioskodawca składa „pod rygorem odpowiedzialności karnej” „oświadczenie o rodzaju przeważającej działalności”, czyli o działalności faktycznej, a „oceny spełnienia warunku … w zakresie oznaczenia prowadzonej działalności gospodarczej według [PKD] 2007 dokonuje się na podstawie danych zawartych w rejestrze REGON w brzmieniu na dzień 30 września 2020 r.”

Sąd Apelacyjny w Poznaniu, 8.05.2024, III AUa 38/22 (SAOS 504949), oddalając apelację ZUS, aprobował ocenę sądu
okręgowego: „dwa podmioty – adresaci art. 15zs2 ustawy covidowej mają wypowiadać się na tę samą okoliczność według
odmiennych kryteriów … Już na pierwszy rzut oka widoczna jest niespójność i nieracjonalność tej regulacji”. Sąd uznał
wpis w REGON za domniemanie, które można obalić. Ta sama formuła z REGON jest w art. 15gga ust. 2, 15gga¹ ust. 2,
15zs⁴ ust. 2, 15zze4 ust. 3 i 15zze4a ust. 2. Brzmienie bez zmian, ale świadczenia dotyczyły jesieni 2020 r., więc
znaczenie jest dziś historyczne.

### D9 #13. (drobne) Kodeks postępowania karnego art. 51 § 1 wobec art. 49 § 2 pkt 2: pokrzywdzonym może być „inna jednostka organizacyjna, której odrębne przepisy przyznają zdolność prawną” (np. spółka jawna), a za pokrzywdzonego, który nie jest osobą fizyczną, „czynności procesowych dokonuje organ uprawniony do działania w jego imieniu”; spółki osobowe nie mają organów, reprezentują je wspólnicy

Sąd Apelacyjny w Katowicach, 28.12.2017, II AKa 492/17 (SAOS 339808): „W przypadku pokrzywdzonych spółek jawnych
i innych ułomnych osób prawnych przyjąć należy, iż – pomimo niedostosowania treści art. 51 § 1 k.p.k. do zmienionej
treści 49 § 2 k.p.k. – czynności procesowych za taką jednostkę dokonują osoby uprawnione do jej reprezentacji
zgodnie z przepisami określającymi ustrój danej jednostki”. Brzmienie obu przepisów bez zmian. Jeden sąd w zbiorze
(uchwała SN I KZP 10/10, którą Savant dołączył, dotyczy art. 51 § 2, nie § 1).

### D9 #14. (drobne) Prawo łowieckie art. 33 ust. 6 zdanie drugie: „Od orzeczenia sądu okręgowego kasacja nie przysługuje”, w sprawach członkostwa w kole i w PZŁ rozpoznawanych w postępowaniu cywilnym, w którym kasację zastąpiła skarga kasacyjna z dniem 6.02.2005

Brzmienie nadała ustawa z 12.12.2013 (DU/2014/228, art. 1 pkt 3, w życiu od 21.04.2014), czyli dziewięć lat po
zmianie k.p.c. Sąd Okręgowy w Ostrołęce, 6.04.2016, I Ca 387/15 (SAOS 220667), musiał najpierw rozstrzygnąć, czy
sprawa należy do wydziału cywilnego czy karnego: „Wynika ona z użycia w treści zmienionego przepisu wyrażenia
»kasacja«, co wskazywałoby na stosowanie do odwołania przepisów procedury karnej, bowiem tylko ta procedura
przewiduje de lege lata taki środek zaskarżenia”. Brzmienie bez zmian.

### D9 #15. (drobne, relikt) Prawo wekslowe art. 38 zdanie drugie i art. 107: „Przedstawienie wekslu w izbie rozrachunkowej jest równoznaczne z przedstawieniem do zapłaty”, a „Rozporządzenie Ministra Skarbu, wydane w porozumieniu z Ministrem Sprawiedliwości, ustali, które instytucje są izbami rozrachunkowemi”

Sąd Okręgowy w Łodzi, 25.04.2014, III Ca 1494/13 (SAOS 49276): „Z uwagi na nieistnienie w chwili obecnej izb
rozrachunkowych jest to przepis martwy, co wymusza bardziej liberalną wykładnię art. 38 zd. I Prawa wekslowego”.
Jedyny akt wykonawczy to rozporządzenie Ministra Skarbu z 25.11.1936 o izbach rozrachunkowych (DU/1936/627), w ELI
„bez statusu”; urzędu Ministra Skarbu nie ma. Brzmienie z 1936 r. bez zmian. Znaczenie praktyczne niewielkie:
sąd wypełnia lukę wykładnią zdania pierwszego.

## Partia 5 (13.12.2026): NSA i WSA, KIO, sądy powszechne ze zbiorów JuDDGES

Źródła: `JuDDGES/pl-nsa-enriched` (NSA i WSA, 2,25 mln orzeczeń, dane do początku 2025 r., CC BY 4.0),
`PiotrSty/uzp-orzeczenia-pl` (KIO, ok. 34 tys.), `JuDDGES/pl-court-raw-enriched` (Portal Orzeczeń, bez orzeczeń już
pobranych z SAOS). Fragmenty wokół fraz o błędach ustawodawcy (`tools/d9_nsa.py`): NSA/WSA 69 727 orzeczeń, KIO 2350,
sądy powszechne 6600. Dalej jak wyżej: Snap → Savant ekstrakcja → Savant weryfikacja z obecnym tekstem → lektura.
NSA/WSA: 2049 zarzutów → 615 pozycji w 141 ustawach (230 bez dopasowania do aktu); weryfikacja: aktualna 279 (185 to luki),
usunięta 155, przepis uchylony 65, nie do ustalenia 113. Czytane są pozycje inne niż luki. Notatki z lektury:
`results/d9_batch5_notes.md`.

Uwaga do narracji: ponad jedna trzecia wad, które sądy administracyjne opisały, jest już usunięta albo uchylona
(np. k.p.a. art. 46 § 9–10 i art. 126, Ordynacja art. 152a § 6, PoRD art. 84 ust. 3, podwójny pkt 16a w ustawie
o KAS). Pozycje poniżej to te, których tekst do dziś się nie zmienił.

### D9 #16. (drobne) Prawo zamówień publicznych (DU/2019/2019) art. 226 ust. 1 pkt 5: brak zastrzeżenia „z zastrzeżeniem art. 87 ust. 2 pkt 3”, bez którego art. 223 ust. 2 pkt 3 (poprawa innych omyłek) byłby martwy

KIO, 26.11.2021, KIO 3348/21: „Ustawodawca pominął … zastrzeżenie art. 87 ust. 2 pkt 3”; bez niego art. 223 ust. 2
pkt 3 „byłby przepisem martwym”. Izba czyta przepis tak, jakby zastrzeżenie w nim było. Tekst jednolity z 28.07.2026
zastrzeżenia nie ma.

### D9 #17. Ustawa o przekształceniu prawa użytkowania wieczystego gruntów zabudowanych na cele mieszkaniowe (DU/2018/1716) art. 13 ust. 1: przepis wymaga zabudowy mieszkaniowej na 1.01.2019, a jednocześnie przewiduje przekształcenie z dniem oddania budynku do użytkowania, którego wtedy może jeszcze nie być

NSA, 14.03.2024, I OSK 2120/22 i 22.03.2024, I OSK 2227/22: „literalne odczytywanie … prowadzi do wewnętrznej
sprzeczności”, „niefortunna redakcja” (za doktryną). Ten sam przepis w dwóch sprawach w ciągu tygodnia; brzmienie
bez zmian.

### D9 #18. (drobne) Ustawa o utrzymaniu czystości i porządku w gminach (DU/1996/622) art. 9n ust. 1 wobec art. 9x ust. 1: obowiązek nałożony na „podmiot odbierający odpady komunalne”, kara na „przedsiębiorcę odbierającego odpady komunalne”

WSA w Poznaniu, 24.01.2024, II SA/Po 544/23: „niekonsekwencja terminologiczna”. W obecnym tekście „podmiot
odbierający” występuje 15 razy, „przedsiębiorca odbierający” 10 razy.

### D9 #19. Ustawa o CIT (DU/1992/86) art. 7b ust. 1 pkt 1 lit. m wobec pkt 1a: po nowelizacji z 2021 r. (Polski Ład) ten sam przychód z podziału lub połączenia jest jednocześnie przychodem z udziału w zyskach osób prawnych i innym przychodem z zysków kapitałowych

WSA w Gliwicach, 28.01.2025, I SA/Gl 715/24 (za I SA/Gl 14/23): „błąd legislacyjny”. Tekst jednolity z 2.11.2026
bez zmian.

### D9 #20. (drobne) Ordynacja podatkowa art. 80 § 3: „Bieg terminu do zwrotu nadpłaty przerywa …”, a z systematyki wynika, że chodzi o termin wygaśnięcia prawa do zwrotu nadpłaty z § 1

WSA w Gdańsku, 21.01.2025, I SA/Gd 706/24: „błąd ustawodawcy” (za doktryną). Tekst jednolity z 8.10.2026 bez zmian.

### D9 #21. Prawo bankowe art. 105 ust. 1 pkt 2 lit. e: bank ujawnia tajemnicę na żądanie KAS w związku z postępowaniem „przeciwko osobie fizycznej”, a ustawa o KAS (art. 48 ust. 1) prowadzi postępowania „w związku z czynami popełnionymi w zakresie działalności” (in rem)

WSA w Opolu, 5.04.2024, I SA/Op 328/23: „ustawodawca zapomniał o dokonaniu stosownych zmian”. Oba teksty bez
zmian. Sąd sam dopasowuje jedną ustawę do drugiej.

### D9 #22. Prawo budowlane art. 51 ust. 7: przy robotach wykonanych istotnie odmiennie od projektu (art. 50 ust. 1) „przepisy ust. 1 pkt 1 i 2 oraz ust. 3 stosuje się odpowiednio”, bez ust. 1 pkt 3 (projekt zamienny)

„Pominięcie w art. 51 ust. 7 art. 51 ust. 1 pkt 3 stanowi ewidentną omyłkę ustawodawcy” – co najmniej 8 orzeczeń
z lat 2007–2018, m.in. WSA w Gliwicach II SA/Gl 328/06 (31.01.2007) i II SA/Gl 1430/12, WSA w Bydgoszczy
II SA/Bd 1531/13, WSA w Gorzowie Wlkp. II SA/Go 141/17, NSA II OSK 273/16 (19.10.2017), WSA w Białymstoku
II SA/Bk 160/18. Ust. 3 dotyczy sprawdzenia obowiązku z ust. 1 pkt 2, a ust. 7 pomija nakaz sporządzenia projektu
zamiennego, czyli zwykłą drogę legalizacji. Brzmienie w tekście jednolitym z 2026 r. (Dz. U. poz. 524) bez zmian,
także po reformie legalizacji z 2020 r. Najdłużej łatany przepis w tej partii: ponad 10 lat orzeczeń o tej samej
omyłce.

### D9 #23. Ustawa o podatkach i opłatach lokalnych (DU/1991/31) art. 3 ust. 5: po wyodrębnieniu własności lokali podatek od gruntu i części wspólnych ciąży na właścicielach lokali „w zakresie odpowiadającym ich udziałowi w nieruchomości wspólnej”, więc część nieruchomości zostaje nieopodatkowana

NSA, 13.11.2012, II FSK 647/11: nie można podważać wykładni językowej art. 3 ust. 4–5 „nawet wówczas, gdy sposób
jego określenia w ustawie nasuwa … wątpliwości, czy wręcz wydaje się być oczywistym błędem legislacyjnym”. NSA,
15.03.2017, II FSK 497/15: „określona w art. 3 ust. 5 u.p.o.l. proporcja powoduje, że część nieruchomości pozostaje
nieopodatkowana, ale taki sposób opodatkowania … wprowadził ustawodawca i tylko on może go zmienić”. W zbiorze
18 orzeczeń z lat 2010–2017 (m.in. NSA II FSK 2090/11, WSA w Warszawie III SA/Wa 1336/10, WSA w Krakowie
I SA/Kr 902/15). Brzmienie (t.j. Dz. U. 2025 poz. 707) bez zmian. Spór idzie w tę samą stronę od lat: gminy chcą
opodatkować całość, sądy odpowiadają, że to zadanie ustawodawcy.

### D9 #24. (drobne) Ustawa o planowaniu i zagospodarowaniu przestrzennym (DU/2003/717) art. 37 ust. 1 wobec art. 36 ust. 3 i 4: odszkodowanie i opłata planistyczna należą się, gdy właściciel „zbywa” nieruchomość, ale ich wysokość „ustala się na dzień sprzedaży”

„Być może jest to niedopatrzenie ustawodawcy, który przy okazji nowelizacji zastępując termin sprzedaje terminem
zbywa w przepisie art. 36 ust. 4, zapomniał o zmianie także przepisu art. 37 ust. 1” (NSA II OSK 302/08,
5.03.2009); „jeżeli nawet jest to niedopatrzenie ustawodawcy …, to nie może być ono interpretowane na niekorzyść
zobowiązanego”. W zbiorze ok. 18 orzeczeń z lat 2006–2021 (m.in. NSA II OSK 690/10, WSA w Gdańsku II SA/Gd 736/07,
WSA w Krakowie II SA/Kr 272/21). Brzmienie (t.j. Dz. U. 2026 poz. 538) bez zmian.

### D9 #25. (drobne) Ustawa o ochronie gruntów rolnych i leśnych (DU/1995/78) art. 4 pkt 20: drogi dojazdowe do gruntów rolnych i leśnych to „drogi zakładowe prowadzące do gospodarstw rolnych i leśnych oraz drogi wiejskie w rozumieniu przepisów o drogach publicznych”, a ustawa o drogach publicznych takich kategorii nie zna

WSA w Bydgoszczy, 7.12.2021, II SA/Bd 877/21: ustawodawca „nie dostosował jej brzmienia do zmienionej treści
przepisów ustawy o drogach publicznych”. Obecna ustawa o drogach publicznych dzieli drogi na publiczne (krajowe,
wojewódzkie, powiatowe, gminne) i wewnętrzne; słów „droga zakładowa” i „droga wiejska” w niej nie ma (sprawdzone
w tekście DU/1985/60). D3 tego nie złapał, bo odesłanie idzie do pojęcia („w rozumieniu przepisów”), a nie do jednostki.

### D9 #26. (drobne, relikt) Ustawa o stosunku Państwa do Kościoła Katolickiego (DU/1989/154) art. 55 ust. 7 (i ust. 4–5): darowizny są wyłączone z podstawy opodatkowania „podatkiem dochodowym i podatkiem wyrównawczym”, a zwolnienia obejmują świadczenia „na fundusz gminny i fundusz miejski”

NSA, 28.07.2005, II FSK 576/05 (za WSA w Olsztynie III SA 2329/01): przepis mówi „o nieistniejących podatkach:
dochodowym i wyrównawczym, zawartych w ustawach uchylonych od dnia 1 stycznia 1992 r.”; wątpliwe jest nadawanie
nieaktualnym odesłaniom treści z obowiązujących ustaw. Tekst jednolity (Dz. U. 2023 poz. 1966) nadal wymienia podatek
wyrównawczy oraz fundusz gminny i miejski; przypisy Marszałka (18, 19) same wskazują, że te podatki i fundusze
zniesiono.

### D9 #27. (drobne, relikt) Kodeks postępowania administracyjnego art. 145 § 1 pkt 8: wznowienie, gdy decyzja „została wydana w oparciu o inną decyzję lub orzeczenie sądu, które zostało następnie uchylone lub zmienione”, bez stwierdzenia nieważności, które w 1980 r. zastąpiło uchylanie decyzji nieważnych

WSA w Gorzowie Wlkp., 31.01.2006, II SA/Go 626/05: przepis „nie jest … dostosowany do zmian wprowadzonych w wyniku
nowelizacji Kodeksu postępowania administracyjnego w 1980 roku, która odeszła od konstrukcji uchylenia decyzji jako
nieważnej, wprowadzając stwierdzenie nieważności decyzji”; sąd za SN (III ARN 21/96) i doktryną czyta „uchylone”
jako obejmujące stwierdzenie nieważności. W weryfikacji NSA ten sam przepis ma też 6 orzeczeń o braku odesłania do
trybu art. 156. Brzmienie (tekst Kancelarii Sejmu, stan 12.12.2025) bez zmian od ponad 45 lat. Z drugiej, uzupełniającej
ekstrakcji (`results/d9_verify_nsa2.jsonl`: 25 pozycji „aktualnych” poza lukami, pozostałe to spory o wykładnię
przepisów z jednym orzeczeniem).

### Partia 5: słabsze i odrzucone (poza `d9_batch5_notes.md`)

- Ochrona przyrody art. 83f ust. 6 pkt 2 (WSA w Łodzi II SA/Łd 934/22, pomiar „na wysokości 5 cm”): w art. 83f
  5 cm jest konsekwentne (ust. 1 pkt 3, ust. 4, ust. 6), więc to nie omyłka liczbowa; najwyżej niezręczne podpunkty
  o drzewie „bez pnia” na tej wysokości. Odrzucone.
- u.p.e.a. art. 19 § 4 „dyrektor oddziału ZUS” (NSA 2011): ZUS ma dziś oddziały, określenie pasuje. Odrzucone.
- Ordynacja art. 330 (odesłanie do ustawy o zobowiązaniach podatkowych z 1980 r.): przepis przejściowy celowo
  odsyła do starej ustawy. Odrzucone.
- Karta Nauczyciela art. 4 ust. 2 („zarządzenia przewidziane ustawą”, uchwała NSA OPS 7/01): ustawa nadal przewiduje
  zarządzenia (komisje dyscyplinarne, lista obrońców). Odrzucone.
- Świadczenia rodzinne art. 60 ust. 2 (odesłanie do uchylonego art. 12): przepis przejściowy wygasły 31.08.2005,
  historyczne.
- Zakaz propagowania komunizmu art. 6 ust. 3 wobec ust. 1 (NSA II OSK 2049/18, 1852/18, 1200/19): niespójność
  przesłanek opinii IPN; procedura z art. 6 wyczerpana (terminy 2017), historyczne.
- CIT art. 12 ust. 4 pkt 3 po zmianie zasad umorzenia (12 orzeczeń WSA w Warszawie 2013–2023): spór o skutki,
  nie błąd tekstu; do ewentualnej lektury.
- Prawo farmaceutyczne art. 88 ust. 5 (ewidencja prowadzona przez kierownika apteki): postulat, nie wada tekstu.

## Luki wskazywane przez wiele sądów (nie błędy tekstu, lecz brak regulacji)

Savant oznaczył je jako nadal aktualne; przeczytany jest co najmniej jeden fragment każdego. To raczej postulaty
niż usterki redakcyjne, ale liczba orzeczeń pokazuje, ile razy sądy musiały je łatać wykładnią.

- **k.c. art. 411 pkt 1** (32 orzeczenia w zbiorze, głównie seria Sądu Okręgowego w Warszawie z 2016 r., za SA
  w Łodzi): wyjątek „w wykonaniu nieważnej czynności prawnej” rozciągany na świadczenia z niewiążącego konsumenta
  postanowienia umownego (art. 385¹ § 2), „gdyż w przeciwnym razie powstałaby luka w prawie”.
- **k.c. art. 656 § 1** (5): brak odesłania do art. 629 i 632 § 2 (wynagrodzenie) przy umowie o roboty budowlane;
  SN III CZP 41/09: „Brak w art. 656 § 1 k.c. odesłania … otwiera zatem możliwość uznania, że w tym zakresie istnieje
  luka prawna”.
- **k.c. art. 390 § 3 w zw. z art. 64** (5): brak terminu na złożenie oświadczenia przez powoda po wyroku
  zastępującym oświadczenie drugiej strony (SO w Szczecinie, II Ca 1398/19 i II Ca 507/17: „W doktrynie podnosi się,
  że jest to luka w prawie, która wymaga regulacji ustawowej”).

### Luki z sądów administracyjnych (partia 5, 13.12.2026)

209 pozycji „aktualnych” typu luka z NSA/WSA; przeczytane te, które powtarzają się w co najmniej kilku orzeczeniach
(obecny tekst + fragment uzasadnienia). Jak wyżej: to braki regulacji, nie błędy redakcyjne, ale liczba orzeczeń
pokazuje, ile razy sądy musiały je wypełniać same.

- **k.p.a. art. 34: wynagrodzenie kuratora (przedstawiciela osoby nieobecnej).** 53 orzeczenia z lat 2013–2024:
  „W obowiązujących przepisach Kodeksu postępowania administracyjnego, jak też przepisach szczególnych brak jest
  regulacji określających wprost wysokość tego wynagrodzenia i tryb jego przyznawania”; sądy stosują przez analogię
  rozporządzenie MS z 9.03.2018 (sprawy cywilne). Art. 34 (§ 1–2) bez zmian; to samo w Ordynacji (art. 138, 265 § 2:
  5 orzeczeń) i w k.r.o. (art. 179: 3). Najczęściej łatana luka w zbiorze.
- **p.p.s.a. art. 54 § 1: skarga wniesiona do niewłaściwego organu.** 23 orzeczenia z lat 2009–2016: „brak jest
  regulacji, która przewidywałaby konsekwencje wniesienia skargi do organu niewłaściwego”. Przepis nadal mówi tylko
  o wniesieniu „za pośrednictwem organu”. Brak nowszych orzeczeń w zbiorze może znaczyć, że praktyka się ustaliła.
- **Świadczenia rodzinne art. 15b ust. 5 i art. 9 ust. 6: opieka medyczna „nie później niż od 10 tygodnia ciąży”.**
  12 orzeczeń: ustawa nie mówi, co gdy kobieta trafiła pod opiekę później z przyczyn od niej niezależnych. Brzmienie
  bez wyjątku do dziś.

Luki, na które ustawodawca już odpowiedział (Savant oznaczył je jako aktualne, lektura tekstu temu przeczy):
- Świadczenia rodzinne art. 17 ust. 5 pkt 1 lit. a (zbieg świadczenia pielęgnacyjnego z rentą po wyroku TK SK 2/17):
  58 orzeczeń, w obecnym art. 17 nie ma już przesłanki renty (reforma świadczenia pielęgnacyjnego od 2024 r.).
- k.p.a. art. 156 § 2 (pominięcie stwierdzone w wyroku TK P 46/13): 44 orzeczenia; w 2021 r. dodano art. 158 § 3
  (30 lat). Czy w pełni wykonuje wyrok TK, to spór prawniczy, nie nasz.

Odrzucone albo nierozstrzygnięte: CIT art. 16g a fundacja rodzinna (33 „orzeczenia” to głównie sprawy interpretacyjne,
w cytowanym fragmencie lukę podnosi wnioskodawca, nie sąd); Ordynacja art. 74–78 (oprocentowanie nadpłaty przy
niezgodności z prawem UE stwierdzonej innym trybem niż wyrok TSUE; art. 77 § 1 pkt 4a obejmuje dziś także zmianę aktu
normatywnego, ocena wymaga prawnika); ustawa o KAS art. 165 ust. 7 (40 orzeczeń o przekształceniu stosunków służbowych
w 2017 r., przepis przejściowy wyczerpany). Pozostałe luki z 1–4 orzeczeniami nieczytane (lista w
`results/d9_verify_nsa.jsonl`, `results/d9_verify_nsa2.jsonl`).

## Potwierdzenia wcześniejszych pozycji

- **D8 #5 (prekursory materiałów wybuchowych, odesłania do rozporządzenia 98/2013):** Sąd Apelacyjny we Wrocławiu,
  24.07.2025, II AKa 97/23 (SAOS 533127). Sąd okręgowy wyeliminował art. 12 ustawy (DU/2016/669) z kwalifikacji
  prawnej czynu, bo przepis odsyła do uchylonego rozporządzenia 98/2013; apelacja prokuratora, oparta na art. 22
  ust. 2 rozporządzenia 2019/1148, w tej części nieuwzględniona: „Częścią dyspozycji jest tutaj konkretne
  rozporządzenia UE nr 98/2013, a nie norma blankietowa”; „doszło do niedopatrzenia ustawodawcy, który nie dokonał
  stosownej zmiany ustawy, w reakcji na zmianę prawa unijnego. Nie można jednak koniecznej zmiany zastępować
  wykładnią”. Najmocniejszy skutek praktyczny wśród naszych wad: brak skazania z art. 12. Tekst ustawy nadal odsyła
  do 98/2013.
- **D6 #139 (USP art. 100 § 2, „dodatek za wysługę lat”):** w tym samym art. 100 SN (II PK 70/12, za uchwałą
  I PZP 3/10) wskazał niekonsekwencję „na ostatnio zajmowanym stanowisku” (§ 2) i „na stanowisku sędziego” (§ 5 i 8).

## Słabsze i odrzucone (pierwsza weryfikacja)

- **Słabsze (sąd lub SN usunął problem wykładnią, brzmienie bez zmian):** k.w. art. 130 § 3 „gwałt na osobie” wobec
  „przemocy wobec osoby” w art. 280 k.k. (uchwała 7 sędziów SN I KZP 27/08: znaczenie tożsame); k.p.k. art. 124 bez
  poczty specjalnej (uchwała I KZP 28/04); k.s.h. art. 257 § 3 zd. 2 → art. 260 § 2 (III CZP 57/12); ugn art. 68 ust. 3
  (50 % bonifikaty, którą organ „może podwyższyć lub obniżyć”).
- **Słabsze (cd.):** załącznik do ustawy o sposobie ustalania najniższego wynagrodzenia w podmiotach leczniczych
  (DU/2017/1473): nagłówek „według kwalifikacji wymaganych na zajmowanym stanowisku” a wynagrodzenie zależne od
  wykształcenia (SO w Łomży, III Pa 5/22, „Tytuł rubryki tabeli jest w tym zakresie mylący”); spór merytoryczny
  w orzecznictwie, nie oczywisty błąd. K.k. art. 60 § 3 „wobec organu” i § 4 „przed organem” (SN V KKN 188/00) oraz
  art. 74 § 1 „skazany” przed wydaniem wyroku (SN I KZP 17/05): drobne niekonsekwencje terminologiczne.
- **Odrzucone:** ustawa o czasie pracy kierowców art. 21a (po wyroku TK przepis zawężono do przewozów krajowych);
  ustawa o ubezpieczeniach obowiązkowych art. 34 ust. 1 (sądy opisują usterkę, którą usunęła nowela z 11.02.2012;
  Savant błędnie oznaczył ją jako aktualną); Prawo bankowe art. 171 ust. 2 (SN I KZP 9/08: przecinek po „ustawie”
  przed „używa”; obecny tekst ma już „kto, prowadząc działalność zarobkową, wbrew warunkom określonym w ustawie używa”,
  czyli interpunkcję poprawiono; Savant znowu oznaczył jako aktualną).
- **Słabsze (cd. 2):** ustawa o spółdzielniach mieszkaniowych art. 1 ust. 4 (statut wybiera rodzaj praw) wobec
  art. 12 i 17¹⁴ (ustawowe roszczenia członka): niespójność wskazana przez TK w K 42/02 (2005), ustawa od tego czasu
  wielokrotnie zmieniana, brzmienie art. 1 ust. 4 to samo; ustawa systemowa art. 46/47 ust. 2/84 ust. 6 „płatnik”
  (SR Szczecin-Centrum, IX U 22/22, „pewnej niekonsekwencji ustawodawcy”); ustawa o zwolnieniach grupowych art. 5
  ust. 3 (SN II PK 52/06, wykładnia „urlopu trwającego co najmniej 3 miesiące”).
- **Odrzucone (druga partia):** ustawa emerytalna art. 50a ust. 2 bez okresów zasiłkowych z art. 50e ust. 2 (pogląd
  sądu niższej instancji; SN w I UK 366/13, I UK 286/11 i I UK 589/12 uznał pominięcie za celowe). Pozostałe
  „aktualne” z drugiej partii (28) to luki wypełniane wykładnią (odsetki, przedawnienie odszkodowań
  za wywłaszczenie, wznowienie przed KRS, rachunek wspólny), nie wady tekstu.

- **Trzecia partia (postanowienia sygnalizacyjne, 12.12 wieczorem):** frazy „sygnalizacja”, „uchybienia i luki
  w prawie”, „potrzebę podjęcia inicjatywy ustawodawczej” itd. → ok. 11 tys. nowych orzeczeń → Snap 163 → 61 zarzutów
  → 22 „aktualne”. Wady tekstu: #13, #14. Reszta to luki (służebność przesyłu przed 2008 r., brak norm
  dyspozytywnych po klauzulach abuzywnych, k.k.s. art. 7 § 1 zbieg mieszany, odory w Prawie ochrony środowiska,
  terminy w Pzp i ustawie o pozwie zbiorowym) albo słabsze: ustawa emerytalna art. 57 ust. 1 pkt 3 bez okresów
  z art. 7 pkt 7 (SO w Olsztynie, IV U 771/16, wypełnia wykładnią za SN II UK 211/09).
- **Czwarta partia (przepisy martwe, niewydane rozporządzenia, 13.12 w nocy):** 16 fraz → ok. 11 tys. nowych
  orzeczeń (w tym ok. 9 tys. sprostowań z frazy „oczywista omyłka”, odsianych wyzwalaczem) → Snap 49 → 22 zarzuty
  → 8 „aktualnych”. Wada tekstu: #15. Słabsze: Prawo spółdzielcze art. 52 § 1 „powołania (art. 68 Kodeksu pracy)”
  (rozbieżność SN: I PKN 582/98 uznał przepis za podstawę powołania, I PKN 255/00 nie). Odrzucone: Prawo budowlane
  art. 62 ust. 7 (upoważnienie fakultatywne, „może być określony”); reszta to luki lub technika prawodawcza.
- **Pilotaż odwrotny dla D3, D5 i D8 (13.12, 02:00, `tools/d9_pilot.py --src d3|d5|d8`):** 82 pozycje, orzeczenia
  z tym samym artykułem tej samej ustawy, Snap: czy sąd omawia wadę. Bez potwierdzeń: najwyższe p_discusses poza
  jednym to 0,04 (D3), 0,19 (D5 #18, wzmianki o wyroku TK K 2/13) i 0,04 (D8). Jedyne wysokie trafienie (0,987,
  D5 #9, SO w Bydgoszczy IV Ka 770/13) to zarzut obrońcy z 2013 r., że przed wydaniem pierwszego rozporządzenia
  z art. 129h ust. 5 PoRD upoważnienie straży gminnej było „martwe”; dotyczy innego okresu niż luka od 2016 r.
  Wniosek jak przy D6: wady wykryte w tekście rzadko trafiają do uzasadnień.
