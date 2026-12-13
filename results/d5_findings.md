# D5: obligatoryjne upoważnienia ustawowe bez rozporządzenia

Detektor `tools/d5_unimplemented.py` szuka upoważnień do wydania rozporządzenia („określi, w drodze rozporządzenia”)
w obowiązujących ustawach, na które nie powołuje się żadne obowiązujące rozporządzenie (ELI, „Podstawa prawna z art.”).
`d5_titlematch.py` odsiewa rozporządzenia zaindeksowane pod innym ustępem. `d5_triage.py` (Jev) dzieli resztę na
stałe, okresowe, warunkowe i jednorazowe. Tu trafiają tylko pozycje sprawdzone ręcznie. Przy każdej sprawdzono:

- brzmienie i pochodzenie upoważnienia, z datą wejścia w życie;
- wyszukiwanie tytułów w ELI, łącznie z aktami uchylonymi, oraz listę „Akty wykonawcze” ustawy;
- przepisy przejściowe ustawy, która dodała upoważnienie;
- rozporządzenia o pokrewnym przedmiocie, czy nie regulują go na innej podstawie.

Zastrzeżenie: brak rozporządzenia może oznaczać projekt w toku w RCL; projektów nie sprawdzaliśmy.

## Potwierdzone

### 1. Ustawa o Państwowym Ratownictwie Medycznym, art. 45a: maksymalny czas przyjęcia pacjenta od zespołu ratownictwa

- **Przepis:** „Art. 45a. Minister właściwy do spraw zdrowia określi, w drodze rozporządzenia, maksymalny czas na
  przyjęcie pacjenta od zespołu ratownictwa medycznego w szpitalach, o których mowa w art. 44 ust. 1 i art. 45.”
  Upoważnienie obligatoryjne („określi”), bez terminu i warunku.
  - Art. 44 ust. 1 obejmuje najbliższy SOR albo szpital wskazany przez dyspozytora lub koordynatora.
  - Art. 45 obejmuje centra urazowe i jednostki wyspecjalizowane.
- **Pochodzenie:**
  - Ustawa z 24.04.2025 (DU/2025/637, ogł. 15.05.2025), art. 1 pkt 37: „art. 45a otrzymuje brzmienie”.
  - Poprzedni art. 45a (dodany przez DU/2019/1590) dotyczył skutków odmowy przyjęcia pacjenta przez szpital. Ta treść
    przeszła do nowego art. 45b (pkt 38), więc upoważnienie jest nowe i nie miało rozporządzenia-poprzednika.
  - Art. 26 DU/2025/637: wejście w życie po 14 dniach od ogłoszenia. Pkt 37 nie jest wśród wyjątków, więc
    upoważnienie obowiązuje od **30.05.2025** (ELI podaje tę datę).
  - Przepisy przejściowe (art. 11–25) nie wspominają o art. 45a ani o tym rozporządzeniu.
- **Brak rozporządzenia:**
  - Żadne obowiązujące rozporządzenie nie podaje w ELI art. 44, 45 ani 45a ustawy o PRM jako podstawy.
  - Lista „Akty wykonawcze” ustawy liczy 82 akty. Sprawdzono tytuły aktów obowiązujących oraz podstawy aktów z lat
    2025–2026, także uchylonych: żaden nie dotyczy tego przedmiotu.
  - Wyszukiwanie tytułów w ELI („czas na przyjęcie”, „maksymalnego czasu”, „przyjęcia pacjent”) nic nie zwraca.
- **Czy nie reguluje tego inne rozporządzenie:**
  - Rozporządzenie w sprawie SOR (DU/2019/1213, podstawa art. 34) i jego zmiana DU/2026/796 nie określają czasu
    przejęcia pacjenta od zespołu. Rozporządzenie ustala inne rzeczy:
    - czas do pierwszego kontaktu z lekarzem według kategorii pilności (10–240 min);
    - 5 minut na transport od lądowiska do oddziału;
    - obowiązek wpisania do regulaminu maksymalnego czasu decyzji o przyjęciu na oddział.
  - Rozporządzenie o systemie obsługi pacjenta w SOR (DU/2021/1182, podstawa art. 33a ust. 12) i jego zmiana
    DU/2026/963 dotyczą pomiaru czasu oczekiwania od pobrania biletu.
- **Ocena:**
  - Od 30.05.2025 (ponad 18 miesięcy przed stanem na 10.12.2026) minister nie wydał rozporządzenia, które ustawa
    nakazuje wydać.
  - Art. 45b przewiduje karę umowną lub rozwiązanie umowy z NFZ tylko za *odmowę* przyjęcia.
  - Czas, przez jaki zespół ratownictwa czeka przy szpitalu na przekazanie pacjenta, nie ma żadnej normy, choć
    ustawodawca chciał ją ustanowić.

### 2. Ustawa o elektromobilności, art. 41 ust. 6: rozporządzenie wygasło 25.12.2024 i nie wydano nowego

- **Przepis (obowiązujący):** „Minister właściwy do spraw gospodarki surowcami energetycznymi w porozumieniu
  z ministrem właściwym do spraw energii określi, w drodze rozporządzenia, szczegółowy sposób:
  1) formułowania i udostępniania informacji, o których mowa w ust. 1,
  2) oznakowania miejsc tankowania lub ładowania pojazdu samochodowego paliwem alternatywnym, w tym urządzeń
     służących do tankowania lub ładowania (…)”.
  Ust. 1 to informacja o rodzaju paliwa alternatywnego: w instrukcji, na korku wlewu lub gnieździe, w salonie sprzedaży.
- **Historia:**
  - Rozporządzenie Ministra Klimatu z 27.08.2020 (DU/2020/1560) wydano na podstawie art. 41 ust. 6 w pierwotnym
    brzmieniu.
  - Ustawa z 2.12.2021 (DU/2021/2269, w życie 24.12.2021), art. 1 pkt 26 lit. b, zmieniła art. 41 ust. 6: uchyliła
    pkt 3 i skreśliła część wytycznych.
  - Art. 38 tej ustawy: dotychczasowe przepisy wykonawcze z art. 41 ust. 6 „zachowują moc do dnia wejścia w życie
    przepisów wykonawczych wydanych na podstawie art. 41 ust. 6 (…) w brzmieniu nadanym niniejszą ustawą, jednak nie
    dłużej niż przez 36 miesięcy od dnia wejścia w życie niniejszej ustawy”, czyli do 24.12.2024.
  - ELI: DU/2020/1560 ma status „uznany za uchylony” z datą 25.12.2024 („Uchylenia wynikające z”: DU/2021/2269).
  - Późniejsze nowelizacje ustawy zmieniającej (DU/2023/1681, DU/2024/1006, DU/2024/1853) nie przedłużają art. 38.
- **Brak nowego rozporządzenia:**
  - Żadne obowiązujące rozporządzenie nie podaje art. 41 ustawy o elektromobilności jako podstawy.
  - Wyszukiwanie tytułów w ELI („paliwa alternatywnego”, „oznakowania miejsc tankowania”, „paliw alternatywnych”,
    „stacji ładowania”) zwraca tylko DU/2020/1560 i akty o innym przedmiocie:
    - DU/2021/1738 o informowaniu o rodzaju paliwa *ciekłego*, na podstawie ustawy o systemie monitorowania jakości
      paliw;
    - wzory zgłoszeń do Ewidencji Infrastruktury Paliw Alternatywnych;
    - wymagania techniczne stacji ładowania.
- **Ocena:**
  - Ustawodawca dał ministrowi 36 miesięcy na wydanie nowego rozporządzenia, a ten termin minął bez niego.
  - Od 25.12.2024 (prawie 2 lata przed stanem na 10.12.2026) obowiązki informacyjne i obowiązek oznakowania z art. 41
    ust. 1–2a nadal obowiązują, a ich kontrolę prowadzi Inspekcja Handlowa (ust. 5). Krajowego rozporządzenia, które
    określa „szczegółowy sposób” ich wykonania, nie ma. Nie sprawdzaliśmy, na ile lukę wypełniają akty UE lub normy.
  - Wzorzec jest typowy: przepis przejściowy „zachowują moc (…) nie dłużej niż N miesięcy” zadziałał, a rozporządzenia
    nie wydano.

### 3. (słabsze) Prawo bankowe, art. 105a ust. 7: od 2015 r. nie ma rozporządzenia o zakresie danych przetwarzanych po wygaśnięciu kredytu

- **Przepis (obowiązujący):** „Minister właściwy do spraw instytucji finansowych, po zasięgnięciu opinii właściwych
  nadzorów, określi, w drodze rozporządzenia, szczegółowy zakres przetwarzanych informacji, o których mowa w ust. 6,
  oraz tryb ich usuwania (…)”.
  - Ust. 6 odsyła do informacji przetwarzanych na podstawie ust. 3 i 4:
    - ust. 3: dane dłużnika, który zalegał ponad 60 dni, przetwarzane bez zgody do 5 lat;
    - ust. 4: dane do metod wewnętrznych z rozporządzenia CRR, przetwarzane do 12 lat.
  - Upoważnienie jest obligatoryjne.
- **Historia:**
  - Rozporządzenie MF z 27.03.2007 (DU/2007/373) wydano na podstawie art. 105a ust. 7. Wcześniej obowiązywało
    DU/2005/1596 na podstawie ust. 5 w ówczesnej numeracji.
  - W 2015 r. dwie ustawy zmieniły przepisy, do których odsyła upoważnienie:
    - DU/2015/1357 zmieniła ust. 1–3 (daty wejścia w życie poszczególnych jej części nie ustalaliśmy);
    - DU/2015/1513, w życie 1.11.2015, zmieniła ust. 4.
  - Samych ust. 6 i 7 nie zmieniono. Żadna z ustaw nie ma przepisu przejściowego o dotychczasowych przepisach
    wykonawczych z art. 105a.
  - ISAP/ELI uznaje DU/2007/373 za uchylone z dniem 1.11.2015 („Uchylenia wynikające z”: DU/2015/1513, DU/2015/1357).
- **Brak nowego rozporządzenia:**
  - Na liście aktów wykonawczych Prawa bankowego jest tylko DU/2016/971, wydane na podstawie art. 105 ust. 7
    (wymiana danych z instytucjami pożyczkowymi). Na podstawie art. 105a nie ma żadnego obowiązującego aktu.
  - Wyszukiwanie tytułów w ELI („wygaśnięciu zobowiązania”, „tajemnicę bankową”, „tajemnicy bankowej”, „trybu ich
    usuwania”) zwraca tylko dwa uchylone rozporządzenia MF (2005, 2007) oraz akty o ABW i CBA.
- **Ocena i zastrzeżenie:**
  - Albo rozporządzenie z 2007 r. wygasło w 2015 r., jak przyjmuje ISAP, i od 11 lat brakuje aktu, który ustawa każe
    wydać, albo ISAP błędnie uznał je za uchylone i obowiązuje akt dopasowany do stanu prawnego sprzed 2015 r.
  - Ocena, czy zmiana ust. 1–4 przy niezmienionym ust. 7 powoduje utratę mocy rozporządzenia, należy do prawnika.
    Dlatego to znalezisko oznaczamy jako słabsze.
  - Od 25.05.2018 przetwarzanie tych danych podlega także RODO. Nie badaliśmy, czy ustawodawca uznał upoważnienie za
    zbędne; jeśli tak, należało je uchylić.

### 4. Prawo lotnicze, art. 128b: rozporządzenie wygasło 2.10.2020, a cały artykuł odsyła do uchylonego rozporządzenia UE

- **Przepis (obowiązujący):**
  - Art. 128b ust. 1–2: instytucja zapewniająca służby żeglugi powietrznej informuje Prezesa ULC o zmianach
    w „systemach funkcjonalnych, o których mowa w rozporządzeniu Komisji (UE) nr 1034/2011”. Prezes zatwierdza je na
    podstawie art. 9 i 10 tego rozporządzenia.
  - Ust. 4 (obligatoryjny): minister określi w rozporządzeniu tryb przekazywania informacji (pkt 1) oraz warunki
    zatwierdzeń „o których mowa w art. 9 ust. 1 / art. 10 ust. 3 rozporządzenia nr 1034/2011/UE” (pkt 2–3).
- **Historia:**
  - Rozporządzenie MTBiGM z 21.03.2013 „w sprawie zmian w systemach funkcjonalnych…” (DU/2013/431) wydano na
    podstawie art. 128b ust. 4.
  - Ustawa z 14.12.2018 (DU/2019/235, w życie 1.04.2019), art. 1 pkt 83, zmieniła art. 128b: nowe brzmienie ust. 1,
    dodany ust. 1a.
  - Art. 18 tej ustawy: dotychczasowe przepisy wykonawcze m.in. z art. 128b ust. 4 „zachowują moc do dnia wejścia
    w życie przepisów wykonawczych wydanych (…) na podstawie (…) art. 128b ust. 4 (…) w brzmieniu nadanym niniejszą
    ustawą, jednak nie dłużej niż przez 18 miesięcy od dnia wejścia w życie niniejszej ustawy”, czyli do 1.10.2020.
  - ELI: DU/2013/431 „uznany za uchylony” z datą 2.10.2020 („Uchylenia wynikające z”: DU/2019/235).
- **Brak nowego rozporządzenia:**
  - Żadne obowiązujące rozporządzenie nie podaje art. 128b jako podstawy.
  - Wyszukiwanie tytułów w ELI („systemach funkcjonalnych”, „służb żeglugi powietrznej”) nie zwraca następcy.
- **Odesłanie do uchylonego aktu UE:**
  - Rozporządzenie wykonawcze Komisji (UE) 2017/373 według swojego tytułu uchyla rozporządzenie 1034/2011 (oraz
    1035/2011) i stosuje się od 2.01.2020.
  - Mimo to obowiązujący art. 128b ust. 1, 1a, 2 i 4 nadal odsyła do 1034/2011 i jego art. 9 i 10. Nowelizacja
    z 2018 r. (ogł. 2019) wpisała to odesłanie na nowo w ust. 1, choć akt UE był już wtedy uchylony z odroczonym
    terminem stosowania.
- **Ocena:**
  - Krajowe rozporządzenie wygasło 2.10.2020 i nie wydano nowego, mimo terminu 18 miesięcy.
  - Upoważnienie każe określić warunki zatwierdzeń z artykułów uchylonego aktu UE, więc w obecnym brzmieniu nie da
    się go sensownie wykonać.
  - To podwójny defekt: luka wykonawcza i nieaktualne odesłanie do prawa UE. Przepis wymaga nowelizacji
    (odesłanie do 2017/373) albo uchylenia.
  - Zastrzeżenie: na podstawie samego tytułu nie badaliśmy, czy 2017/373 zawiera odpowiedniki art. 9 i 10
    rozporządzenia 1034/2011.

### 5. Ustawa o wspieraniu rozwoju usług i sieci telekomunikacyjnych, art. 16a ust. 9: od 23.10.2023 nie ma rozporządzenia o wsparciu z Funduszu Szerokopasmowego

- **Przepis (obowiązujący):** „Minister właściwy do spraw informatyzacji określi, w drodze rozporządzenia,
  szczegółowe warunki i tryb udzielania wsparcia ze środków Funduszu (…)”.
  - Fundusz Szerokopasmowy nadal udziela wsparcia: ust. 4 pkt 1–2 (dofinansowanie i pożyczki na sieci,
    pobudzanie popytu), ust. 5 (nabory), ust. 7 (umowy).
- **Historia:**
  - Rozporządzenie Ministra Cyfryzacji z 13.04.2021 (DU/2021/837) wydano na podstawie art. 16a ust. 9 i zmieniano
    je trzy razy (DU/2022/570, DU/2022/728, DU/2023/323).
  - Ustawa z 15.09.2022 (DU/2022/2164, w życie 22.10.2022) zmieniła art. 16a ust. 3, 4 i 8.
  - Jej art. 6: dotychczasowe przepisy wykonawcze z art. 16a ust. 9 „zachowują moc do dnia wejścia w życie przepisów
    wykonawczych wydanych na podstawie art. 16a ust. 9 (…), jednak nie dłużej niż przez 12 miesięcy”.
  - ELI: DU/2021/837 i jego zmiany są „uznane za uchylone” z datą 23.10.2023 („Uchylenia wynikające z”:
    DU/2022/2164).
- **Brak nowego rozporządzenia:**
  - Wyszukiwanie tytułów w ELI („Funduszu Szerokopasmowego”, „szerokopasmow”) zwraca tylko akty uchylone albo
    pomoc na innej podstawie: FERC 2021–2027 (DU/2023/405, ustawa o polityce spójności), KPO (DU/2022/2604) i starsze
    programy.
  - Żadne obowiązujące rozporządzenie nie podaje art. 16a jako podstawy.
- **Ocena:**
  - Ustawodawca sam wyznaczył 12 miesięcy na nowe rozporządzenie. Termin minął 22.10.2023, czyli ponad 3 lata
    przed stanem na 10.12.2026, a rozporządzenia nie ma.
  - Fundusz w tym czasie dostawał nowe przychody i cele (ust. 3 pkt 3a, 7; ust. 4 pkt 2c–2e, dodane m.in. przez
    Prawo komunikacji elektronicznej), ale nadal nie ma „szczegółowych warunków i trybu udzielania wsparcia”.
  - Nie sprawdzaliśmy, czy w tym okresie prowadzono nabory z art. 16a ust. 5.

### 6. (słabsze) Ustawa o przeciwdziałaniu narkomanii, art. 38 ust. 5: od 1.03.2017 nie ma rozporządzenia o zgłaszaniu podejrzanych transakcji prekursorami

- **Przepis (obowiązujący):** minister zdrowia (w porozumieniu z MF i MSWiA) „określi, w drodze rozporządzenia”:
  1) szczegółowy sposób przekazywania informacji o podejrzanych zamówieniach i transakcjach prekursorami (ust. 1–2),
  2) sposób prowadzenia ich ewidencji przez GIF i GIS,
  3) tryb powiadamiania Policji, SG i KAS o zatrzymaniu przesyłki oraz wzór powiadomienia,
  4) tryb postępowania z przesyłką.
  Upoważnienie jest obligatoryjne.
- **Historia:**
  - Rozporządzenie MZ z 11.09.2007 (DU/2007/1277) „w sprawie sposobu postępowania w przypadkach wzbudzających
    podejrzenia, co do zgodności z przepisami…” wydano na podstawie art. 38 ust. 5.
  - Przepisy wprowadzające ustawę o KAS (DU/2016/1948, art. 95 pkt 3, w życie 1.03.2017) zmieniły tylko ust. 3,
    czyli krąg powiadamianych organów (organy KAS zamiast celnych). Ustawa nie ma przepisu przejściowego
    o przepisach wykonawczych z art. 38 ust. 5.
  - ISAP/ELI uznaje DU/2007/1277 za uchylone z dniem 1.03.2017 („Uchylenia wynikające z”: DU/2016/1948).
- **Brak nowego rozporządzenia:** żadne obowiązujące rozporządzenie nie podaje art. 38 jako podstawy. Wyszukiwanie
  tytułów w ELI („wzbudzających podejrzenia”, „prekursor”) zwraca tylko rozporządzenia o innym przedmiocie:
  zezwolenia, wykazy, postępowanie ze środkami.
- **Ocena i zastrzeżenie:** to ten sam wzorzec co w #3.
  - Jeśli ISAP ma rację, od prawie 10 lat nie ma aktu z obligatoryjnego upoważnienia, a obowiązek przedsiębiorców
    z ust. 1 działa bez określonego „sposobu przekazywania”.
  - Jeśli ISAP się myli, obowiązuje rozporządzenie wskazujące organy celne, które od 2017 r. nie istnieją w tej
    postaci.

### 7. Ustawa o uruchamianiu środków z budżetu UE na WPR, art. 9a ust. 5: rozporządzenie wygasło 2.09.2019, a artykuł opiera się na uchylonym rozporządzeniu UE

- **Przepis (obowiązujący):** art. 9a reguluje wykaz beneficjentów „o którym mowa w art. 44a rozporządzenia
  nr 1290/2005” i informacje „określone w art. 1 ust. 1 rozporządzenia Komisji (WE) nr 259/2008”. Ust. 5
  (obligatoryjny): minister rozwoju wsi „określi, w drodze rozporządzenia, tryb, formę i terminy przekazywania przez
  agencję płatniczą informacji (…), mając na względzie wykonanie przepisów rozporządzenia nr 259/2008 (…)”.
- **Historia:**
  - Rozporządzenia MRiRW z 12.12.2008 (DU/2008/1603) i 8.06.2012 (DU/2012/682) wydano na podstawie art. 9a ust. 5.
  - Przepisy wprowadzające ustawę o KOWR (DU/2017/624, art. 30 zmienia tę ustawę, w życie 1.09.2017) zmieniły
    art. 9a ust. 1, 2, 4 i 5 (m.in. organ: minister zamiast jednostki koordynującej).
  - Art. 34 ust. 1 pkt 4 tej ustawy: przepisy wykonawcze z art. 9a ust. 5 zachowują moc do wydania nowych, „nie
    dłużej jednak niż przez 24 miesiące”, czyli do 1.09.2019.
  - ELI: DU/2012/682 „uznany za uchylony” z datą 2.09.2019 („Uchylenia wynikające z”: DU/2017/624).
- **Brak nowego rozporządzenia:**
  - Żadne obowiązujące rozporządzenie nie podaje art. 9a jako podstawy.
  - Tytuły w ELI („agencje płatnicze”, „agencji płatniczej”) zwracają tylko akty o innym przedmiocie, głównie
    akredytacje agencji płatniczych.
- **Odesłanie do uchylonego prawa UE:** rozporządzenie Komisji (WE) nr 259/2008 uchylił art. 63 rozporządzenia
  wykonawczego Komisji (UE) nr 908/2014 (w 2014 r., z okresem przejściowym dla płatności za lata budżetowe sprzed
  2014 r.). Nie weryfikowaliśmy przepisu uchylającego rozporządzenie Rady 1290/2005, które zastąpiło rozporządzenie
  1306/2013.
- **Ocena:**
  - Artykuł 9a w całości wykonuje unijny reżim publikacji beneficjentów z okresu 2007–2013, który już nie
    obowiązuje.
  - Ustawodawca w 2017 r. go znowelizował i dał 24 miesiące na nowe rozporządzenie. Rozporządzenia nie wydano,
    a przepisu nie uchylono.
  - Martwy przepis z obligatoryjnym upoważnieniem, wiszący od 2019 r. Wzorzec ten sam co #4 (Prawo lotnicze).

### 8. (słabsze) Ustawa o zaopatrzeniu inwalidów wojennych, art. 23b ust. 6: od 1.01.2016 nie ma rozporządzenia o trybie refundacji składki OC

- **Przepis (obowiązujący):**
  - Inwalidzie wojennemu I i II grupy przysługuje refundacja 50% składki OC lub autocasco (ust. 1–5).
  - Ust. 6 (obligatoryjny): minister zabezpieczenia społecznego „określi, w drodze rozporządzenia, tryb postępowania
    przy przyznawaniu i wypłacaniu refundacji, w szczególności terminy rozpatrywania wniosków (…)”.
- **Historia:**
  - Rozporządzenie MPiPS z 23.12.2002 (DU/2002/1993) wydano na podstawie art. 23b ust. 6.
  - Ustawa o działalności ubezpieczeniowej i reasekuracyjnej (DU/2015/1844, art. 442, w życie 1.01.2016) zmieniła
    tylko ust. 1, czyli odesłanie do nowej ustawy ubezpieczeniowej. Nie ma przepisu przejściowego o przepisach
    wykonawczych z art. 23b.
  - ISAP/ELI uznaje DU/2002/1993 za uchylone z dniem 1.01.2016 („Uchylenia wynikające z”: DU/2015/1844).
- **Brak nowego rozporządzenia:** żadne obowiązujące rozporządzenie nie podaje art. 23b jako podstawy. Tytuły w ELI
  („refundacji składki”, „inwalidów wojennych”) zwracają tylko DU/2002/1993 i akty o innym przedmiocie.
- **Ocena i zastrzeżenie:** ten sam wzorzec co #3 i #6.
  - ISAP uznał rozporządzenie za uchylone po nowelizacji, która zmieniła tylko odesłanie w przepisie
    merytorycznym.
  - Jeśli ISAP ma rację, od prawie 11 lat organy rentowe wypłacają refundację bez rozporządzenia o trybie.
  - Jeśli się myli, błąd jest w metadanych ISAP.

### 9. (słabsze) Prawo o ruchu drogowym, art. 129h ust. 5: od 1.01.2016 nie ma rozporządzenia o lokalizacji, oznakowaniu i pomiarach fotoradarów

- **Przepis (obowiązujący):** minister właściwy do spraw transportu „określi, w drodze rozporządzenia”:
  - pkt 1: warunki lokalizacji stacjonarnych urządzeń rejestrujących i obudów w pasie drogowym;
  - pkt 2: sposób ich oznakowania;
  - pkt 3: sposób dokonywania pomiarów, „biorąc pod uwagę możliwość błędu kierowcy do 10 km/h włącznie”.
  - Pkt 4 jest uchylony.
- **Historia:**
  - Rozporządzenie MTBiGM z 14.03.2013 (DU/2013/366, „Na podstawie art. 129h ust. 5”) uchyliło wprost
    wcześniejsze rozporządzenie MI z 17.06.2011 (DU/2011/770) o tym samym tytule.
  - DU/2013/366 regulowało w § 1 pkt 1–3 materię obecnych pkt 1–3 (m.in. lokalizacja na 40 miesięcy, odstępy
    500 m, opinia komendanta wojewódzkiego Policji). Pkt 4 dotyczył kontroli prowadzonej przez strażników gminnych.
  - Ustawa z 24.07.2015 (DU/2015/1335, w życie 1.01.2016) odebrała strażom gminnym fotoradary. W art. 129h zmieniła
    tylko ust. 5: „w pkt 3 średnik zastępuje się kropką i uchyla się pkt 4”. Nie ma przepisu przejściowego
    o przepisach wykonawczych.
  - ISAP/ELI uznaje DU/2013/366 za uchylone z dniem 1.01.2016 („Uchylenia wynikające z”: DU/2015/1335).
- **Brak nowego rozporządzenia:**
  - Żadne obowiązujące rozporządzenie nie podaje art. 129h jako podstawy. Z art. 129 inne podstawy mają tylko
    129j, 129fb i 129fc.
  - Tytuły w ELI („warunków lokalizacji”, „urządzeń rejestrujących”, „dokonywania pomiarów”) zwracają tylko
    DU/2011/770 i DU/2013/366.
  - W ustawie nie ma innego upoważnienia o lokalizacji urządzeń rejestrujących.
- **Ocena i zastrzeżenie:** ten sam wzorzec co #3, #6 i #8.
  - ISAP uznał całe rozporządzenie za uchylone, bo nowelizacja usunęła jeden z czterech zakresów upoważnienia.
  - Jeśli ISAP ma rację, od prawie 11 lat brakuje aktu z obligatoryjnego upoważnienia, a ustawowa tolerancja
    10 km/h ma działać przez rozporządzenie, którego nie ma.
  - Jeśli się myli, rozporządzenie z 2013 r. obowiązuje w zakresie pkt 1–3, a błąd jest w metadanych ISAP.
  - Uwaga techniczna: ELI zapisuje podstawę DU/2013/366 jako „art. 129 h ust. 5” ze spacją, więc parser jej nie
    przypisał. To jeszcze jeden powód, żeby krzyżować D5 z preambułami.

### 10. Ustawa o szczególnej opiece geriatrycznej, art. 24 ust. 4: od 1.01.2024 brak rozporządzenia o dziennym ośrodku opieki geriatrycznej

- **Przepis (obowiązujący od 1.01.2024, bez zmian):** minister zdrowia „określi, w drodze rozporządzenia, sposób
  funkcjonowania i minimalny zakres świadczeń realizowanych przez dzienny ośrodek opieki geriatrycznej”.
  - Każde „centrum zdrowia 75+” musi mieć co najmniej jeden taki ośrodek (art. 22 pkt 2).
  - Ust. 1–3 określają tylko ramy: czasowa opieka dzienna, wyżywienie, transport, najwyżej 12 tygodni w roku.
- **Brak rozporządzenia:**
  - Ustawa (DU/2023/1831) nie ma w ELI żadnego aktu wykonawczego. Art. 24 ust. 4 to jej jedyne upoważnienie do
    wydania rozporządzenia.
  - W tytułach ELI nie ma żadnego aktu z „geriatryczn” poza ustawą i jej tekstami jednolitymi.
  - Trzy nowelizacje (DU/2024/834, DU/2024/1897, DU/2026/160) nie zmieniały art. 24. Zmieniły organ w art. 43
    i nazwę w art. 28.
- **Ocena:** obligatoryjne upoważnienie nie jest wykonane od prawie 3 lat. Zastrzeżenie: powiaty mają 5 lat na
  utworzenie centrów (art. 55, do 1.01.2029). Nie sprawdzaliśmy, ile centrów już działa, więc nie wiemy, czy brak
  rozporządzenia ma dziś praktyczne skutki. Formalnie jest to jednak luka od dnia wejścia ustawy w życie.

### 11. Ustawa o publicznej służbie krwi, art. 17 ust. 17 i 19: od 2016 r. brak rozporządzeń o prowadzeniu systemu e-krew

- **Przepisy (obowiązujące):**
  - Ust. 17: minister zdrowia „określi, w drodze rozporządzenia, sposób prowadzenia systemu e-krew”, w tym:
    - sposób i format wymiany danych z systemami podmiotów leczniczych i Systemem Monitorowania Zagrożeń;
    - sposób i format przekazywania danych z urządzeń specjalistycznych;
    - sposób rozstrzygania rozbieżności danych.
  - Ust. 19: Minister Obrony Narodowej określi, w drodze rozporządzenia, sposób przekazywania do e-krew danych
    żołnierzy pełniących służbę poza granicami państwa.
  - Ust. 18 odsyła do obu rozporządzeń („przepisy wydane na podstawie ust. 17 stosuje się w zakresie
    nieokreślonym w przepisach wydanych na podstawie ust. 19”).
  - System przechowuje dane dawców przez 60 lat (ust. 12).
- **Historia:**
  - System e-krew i oba upoważnienia wprowadziła ustawa z 20.05.2016 (DU/2016/823, art. 1 pkt 11, w życie
    11.09.2016).
  - Jej przepisy przejściowe pozwalały przekazywać dane „w zakresie wynikającym z możliwości technicznych systemu
    e-krew”, pierwotnie do 31.12.2019. Nowelizacje DU/2019/1590 i DU/2020/1493 przesunęły ten termin do 31.05.2022,
    a obowiązek przekazywania danych do e-krew wprowadziły od 1.06.2022 (art. 8 ust. 2 i art. 9).
  - Późniejsze zmiany art. 17 to tylko ust. 3 (administrator danych, DU/2019/730). Ust. 17 i 19 mają brzmienie
    z 2016 r.
- **Brak rozporządzeń:**
  - Wśród aktów wykonawczych ustawy w ELI żaden nie ma podstawy w art. 17 ust. 17 ani 19.
  - Jedyne akty z art. 17 to dawne rozporządzenia z ust. 3 o rejestrze dawców krwi (DU/2005/918 i jego zmiana
    DU/2010/1426), uchylone.
  - Tytuły w ELI z „e-krew” nie zwracają nic.
- **Ocena:** dwa obligatoryjne upoważnienia nie są wykonane od ponad 10 lat. Od 1.06.2022, czyli od 4,5 roku,
  system ma działać w pełnym zakresie bez rozporządzenia o sposobie jego prowadzenia i formacie wymiany danych.
  Nie badaliśmy, jak system działa w praktyce, np. na podstawie dokumentacji technicznej administratora.

### 12. Ustawa o godle, barwach i hymnie, art. 3 ust. 4 i art. 16d: tablice i pieczęcie urzędowe od 21 lat regulowane rozporządzeniem z 1955 r.

- **Przepisy (obowiązujące):** Rada Ministrów „określi, w drodze rozporządzenia”:
  - wzory, wymiary i sposób umieszczania urzędowych tablic z godłem i napisem na budynkach siedzib urzędów
    (art. 3 ust. 4);
  - wymiary, sposób używania i strzeżenia urzędowych pieczęci, tryb ich zamawiania, sposób wyrobu i nadzór nad
    wyrobem (art. 16d).
- **Historia:**
  - Oba upoważnienia dodała ustawa z 28.07.2005 (DU/2005/1439, art. 1 pkt 2 lit. b i pkt 4, w życie 24.09.2005).
  - Ta sama ustawa uchyliła w art. 3 resztę dekretu z 7.12.1955 o godle i barwach PRL oraz o pieczęciach
    państwowych (DU/1955/314). Ustawa z 1980 r. uchyliła go wcześniej tylko „w części dotyczącej godła i barw”.
  - Art. 2 tej ustawy stanowi: „Akty prawne wydane w celu wykonania dekretu (…) zachowują moc do czasu wydania
    rozporządzeń wymaganych przez ustawę (…) w brzmieniu nadanym niniejszą ustawą”. Nie ma terminu końcowego.
- **Brak nowych rozporządzeń:**
  - Żaden akt wykonawczy ustawy o godle nie ma podstawy w art. 3 ust. 4 ani 16d.
  - Tytuły w ELI („urzędowych pieczęci”, „tablic z godłem”, „urzędowych tablic”) zwracają rozporządzenie Rady
    Ministrów z 7.12.1955 w sprawie tablic i pieczęci urzędowych (DU/1955/316) i jego zmiany z lat 1970–1991.
  - ISAP oznacza DU/1955/316 jako „obowiązujący”. Jego podstawa prawna to art. 12 dekretu, uchylonego w 2005 r.
- **Ocena:** dwa obligatoryjne upoważnienia nie są wykonane od 21 lat. Dzięki przepisowi przejściowemu bez terminu
  materię nadal reguluje rozporządzenie z 1955 r., ostatnio zmienione w 1991 r. Jest to zgodne z literą art. 2 ustawy
  z 2005 r. Ocena takiego „wiecznego” zachowania mocy z punktu widzenia zasad techniki prawodawczej i orzecznictwa
  należy do prawnika. Nie sprawdzaliśmy, czy treść rozporządzenia z 1955 r. pasuje do art. 3 ust. 1a–1b i art. 16c
  (np. kształt i barwy tablic, herb gminy na pieczęci).

### 13. Ustawa o świadczeniach opieki zdrowotnej, art. 31j: rozporządzenie o raportach AOTMiT obowiązywało do 23.01.2019 (pierwszy dzień bez mocy: 24.01.2019), a ISAP pokazuje je jako obowiązujące (znalezione przez D7)

- **Przepis (obowiązujący, niezmieniony od 2014 r.):** minister zdrowia „określi, w drodze rozporządzenia, sposób
  i procedury przygotowania raportu w sprawie oceny świadczenia opieki zdrowotnej, uwzględniając wiedzę z zakresu
  oceny technologii medycznych”.
- **Historia:**
  - Na tej podstawie wydano rozporządzenie MZ z 15.12.2014 (DU/2014/1849, w życie 1.01.2015).
  - Ustawa z 25.05.2017 (DU/2017/1200, w życie 23.07.2017) zmieniła art. 31e–31h, czyli zakres oceny i raportów
    Prezesa Agencji: dodała m.in. „zmianę technologii medycznej” i raport pełny albo skrócony.
  - Jej art. 18: „Dotychczasowe przepisy wykonawcze wydane na podstawie art. 31j (…) zachowują moc do dnia wejścia
    w życie przepisów wykonawczych wydanych na podstawie art. 31j (…), nie dłużej jednak niż przez 18 miesięcy od dnia
    wejścia w życie niniejszej ustawy”, czyli do 23.01.2019 włącznie (art. 112 k.c.; tak samo liczy ELI w #4:
    18 miesięcy od 1.04.2019 → utrata mocy 2.10.2020). W danych Lean `lost_on` = 24.01.2019 (poprawione 12.12.2026,
    audyt dat D5; wcześniej 23.01.2019).
  - Ustawę z 2017 r. zmieniano dwa razy (DU/2019/399, DU/2022/2770), ale tylko jej art. 12 (limity wydatków).
    Termin z art. 18 nie był przedłużany.
- **Stan:**
  - Nowego rozporządzenia z art. 31j nie wydano. W ELI żaden obowiązujący akt nie cytuje art. 31j poza DU/2014/1849.
    Tytuły („oceny świadczenia opieki zdrowotnej”, „raportu w sprawie oceny”) zwracają tylko DU/2014/1849 i jego
    poprzednika z 2009 r.
  - ISAP/ELI nadal oznacza DU/2014/1849 jako „obowiązujący” (IN_FORCE, metadane aktualizowane w 2024 r.).
- **Ocena:** według brzmienia art. 18 rozporządzenie obowiązywało do 23.01.2019 i utraciło moc z końcem tego dnia. Od prawie 8 lat brak więc aktu
  z obligatoryjnego upoważnienia, a oficjalna baza pokazuje jako obowiązujący akt, który nim nie jest. Ten sam
  wzorzec co #2, #4, #5 i #7, tyle że tu ISAP nie odnotował utraty mocy. Zastrzeżenie: nie badaliśmy, czy
  ustawodawca chciał tylko dać ministrowi czas na dostosowanie (art. 31j się nie zmienił). Skutek prawny art. 18
  nie zależy jednak od tego, czy rozporządzenie wydano.

### 14. Ustawa o przeciwdziałaniu praniu pieniędzy (DU/2018/723), art. 79 ust. 3 i art. 94: od 8 lat brak rozporządzeń, więc zawiadomienia do GIIF z mocy przepisu przejściowego idą „w formie pisemnej”

- **Przepisy (obowiązujące w brzmieniu pierwotnym od 13.07.2018, żadna z 34 nowelizacji ustawy ich nie zmieniła):**
  - Art. 79 ust. 1: zawiadomienia o okolicznościach wskazujących na podejrzenie prania pieniędzy (art. 74) oraz
    informacje z art. 76 instytucja obowiązana przekazuje „za pomocą środków komunikacji elektronicznej”.
  - Art. 86 ust. 1: tak samo zawiadomienie o transakcji podejrzanej (wstrzymanie).
  - Art. 79 ust. 3: minister finansów „określi, w drodze rozporządzenia, sposób sporządzania i przekazywania
    zawiadomienia, o którym mowa w art. 74, oraz informacji i dokumentów, o których mowa w art. 76, jak również tryb
    ich przekazywania”.
  - Art. 94: to samo dla zawiadomień z art. 86 ust. 1 i 90 ust. 1, potwierdzeń, żądań wstrzymania lub blokady,
    zwolnień i informacji z art. 89 ust. 8.
  - **Art. 181 ust. 1** (przejściowy): wszystkie te pisma „są przekazywane w formie pisemnej do dnia wejścia w życie
    rozporządzeń, o których mowa w art. 79 ust. 3 i art. 94”. Ust. 2: drogą elektroniczną tylko wtedy, gdy
    instytucja „uzgodniła z Generalnym Inspektorem taki sposób przekazywania”. Bez terminu końcowego.
- **Stan:**
  - Rozporządzeń z art. 79 ust. 3 i art. 94 nie wydano. Jedyne rozporządzenie „sprawozdawcze” to DU/2018/1946
    (podstawa: tylko art. 78 ust. 3, dotyczy informacji o transakcjach ponadprogowych z art. 72 i formularza z art. 77).
  - Przegląd tytułów wszystkich rozporządzeń MF od 2018 r. („zawiadom”, „transakcj”, „Generalnego Inspektora”,
    „terroryzm”, „wstrzymani”, „blokad”) nie dał innego kandydata.
  - Tekst jednolity w ISAP (stan z 8.10.2026) pokazuje art. 181 jako obowiązujący bez zmian.
- **Ocena:**
  - Ustawa ustanawia zasadę elektronicznego przekazywania najważniejszych zawiadomień systemu AML. Przez 8,4 roku
    (od 13.07.2018) tę zasadę wypiera „tymczasowa” forma pisemna z art. 181, a e-kanał działa tylko na podstawie
    indywidualnych uzgodnień z GIIF.
  - To wzorzec #12: prowizorium uzależnione od wydania aktu, którego nikt nie wydał, bez terminu granicznego.
  - Nie badaliśmy praktyki GIIF (np. systemu teleinformatycznego z art. 12 ust. 4 i komunikatów). Zarzut dotyczy
    stanu prawnego, nie tego, czy zawiadomienia faktycznie docierają.
- **Słabiej: art. 84 ust. 4.** Rozporządzenie o elektronicznym przekazywaniu informacji z art. 81 i powiadomień
  z art. 83 też nie zostało wydane. Art. 84 ust. 1 dopuszcza jednak postać papierową, więc brak dotyczy tylko kanału
  elektronicznego.

### 15. Ustawa o zagospodarowaniu wspólnot gruntowych, art. 15 ust. 2: od 30.03.2001 brak rozporządzenia o wzorze statutu spółki, a ISAP pokazuje jako obowiązujące zarządzenie z 1964 r.

- **Przepis** (brzmienie nadane art. 11 ustawy z 2000 r. o zmianie niektórych upoważnień ustawowych do wydawania
  aktów normatywnych, DU/2000/1268, w życiu od 30.03.2001; później bez zmian): „2. Minister właściwy do spraw
  rozwoju wsi określi, w drodze rozporządzenia, wzór statutu spółki, biorąc pod uwagę wymagania, o których mowa
  w art. 17.” Spółka do zagospodarowania wspólnoty jest osobą prawną i działa na podstawie statutu (ust. 1).
- **Brak rozporządzenia:** w wykazach ELI Dz.U. 1918–2026 nie ma żadnego rozporządzenia z „wspólnot… grunt…” ani
  „statut… spół…” od 2001 r. Jedyny akt wykonawczy w ELI to **zarządzenie Ministrów Rolnictwa oraz Leśnictwa
  i Przemysłu Drzewnego z 29.04.1964 w sprawie ustalenia wzoru statutu spółki dla zagospodarowania wspólnoty
  gruntowej** (M.P. 1964 poz. 145, w życiu od 21.05.1964), status ELI „obowiązujący”.
- **Co z zarządzeniem z 1964 r.** Ta sama ustawa z 2000 r. ma dwa przepisy, które prowadzą do różnych wniosków:
  - art. 75 ust. 2: z dniem jej wejścia w życie „tracą moc inne niż wymienione w ust. 1 akty normatywne […]
    ministrów […] wydane przed dniem wejścia w życie Konstytucji […], jeżeli zawierają normy prawne o charakterze
    powszechnie obowiązującym […], z wyjątkiem rozporządzeń”;
  - art. 78: „Akty wydane na podstawie upoważnień ustawowych zmienianych niniejszą ustawą zachowują moc do czasu
    ich zastąpienia przez akty wydane na podstawie niniejszej ustawy” (bez terminu).
- **Ocena:** obligatoryjne upoważnienie nie jest wykonane od ponad 25 lat. Według art. 75 ust. 2 zarządzenie
  straciło moc 30.03.2001 i ISAP pokazuje akt martwy (wzorzec zombie z D1). Według art. 78 trwa jako prowizorium
  bez terminu, czyli zarządzenie ministrów z PRL zastępuje rozporządzenie (wzorzec #12, godło). Która lektura
  jest właściwa, zostawiam prawnikom. W Lean zapisuję wariant z art. 75 (luka od 30.03.2001 i zombie ISAP).

### 16. Prawo lotnicze, art. 65a ust. 2: od 18.09.2011 brak rozporządzenia o wsparciu finansowym inwestycji lotniskowych

- **Przepis** (dodany ustawą DU/2011/1015, art. 1 pkt 37, w życiu 30 dni od ogłoszenia, według ELI od 18.09.2011;
  brzmienie bez zmian, tekst ujednolicony 2026-11-02): „2. Minister właściwy do spraw transportu, kierując się
  potrzebą zapewnienia rozwoju infrastruktury transportowej, określi, w drodze rozporządzenia, szczegółowe
  przeznaczenie, warunki i tryb udzielania wsparcia finansowego, o którym mowa w ust. 1 pkt 2, ze wskazaniem zadań
  inwestycyjnych podmiotów objętych wsparciem.” Ust. 1 pkt 2: finansowanie ze środków publicznych inwestycji
  zarządzających lotniskami użytku publicznego (i lotnisk użytku wyłącznego realizujących usługi w ogólnym interesie
  gospodarczym).
- **Brak rozporządzenia:** z 50 rozporządzeń z „lotnisk” w tytule od 2011 r. żadne nie dotyczy wsparcia ani
  finansowania (są: klasyfikacja i rejestr lotnisk, warunki eksploatacji, opłaty lotniskowe, wymagania techniczne,
  ogrodzenia, służby ratownicze, wykazy lotnisk). ELI nie ma aktu wykonawczego z podstawą art. 65a.
- **Ocena:** obligatoryjne upoważnienie niewykonane od 15 lat. Wsparcie inwestycji lotniskowych idzie w praktyce
  przez programy unijne i reguły pomocy publicznej („zgodnie z przepisami odrębnymi i prawem UE” w ust. 1), więc
  skutek braku rozporządzenia jest raczej systemowy niż praktyczny. Formalnie jest to luka od dnia wejścia w życie.

### 17. (słabsze) Prawo wodne, art. 251e ust. 2: od 1.07.2024 brak rozporządzenia o broni i środkach przymusu inspektorów Inspekcji Wodnej

- **Przepis** (rozdział 2a „Inspekcja Wodna” dodany ustawą o rewitalizacji rzeki Odry, DU/2023/1963, art. 13
  pkt 13, w życiu od 1.07.2024 według art. 27 pkt 2): ust. 1: inspektorzy regionalnej inspekcji wodnej „mogą być
  wyposażeni w broń palną”; ust. 2: minister właściwy do spraw gospodarki wodnej w porozumieniu z ministrem spraw
  wewnętrznych „określi, w drodze rozporządzenia, szczegółowe zasady i warunki posiadania, przechowywania
  i ewidencjonowania broni palnej oraz amunicji do niej, oraz środków przymusu bezpośredniego […]”.
- **Brak rozporządzenia:** w tytułach rozporządzeń od 2023 r. nie ma nic o broni, środkach przymusu ani Inspekcji
  Wodnej (jest tylko mundur, art. 251 ust. 6). ELI nie ma aktu wykonawczego z podstawą art. 251e.
- **Ocena:** obligatoryjne upoważnienie niewykonane od 2,5 roku. Słabsze, bo wyposażenie w broń jest fakultatywne
  („mogą być”); nie wiem, czy inspektorzy broń dostali. Jeśli tak, przechowywanie i ewidencja nie mają przepisów
  wykonawczych.

### 18. Prawo o ruchu drogowym, art. 129g ust. 5: od 31.12.2010 brak rozporządzenia o wzorach dokumentów GITD w sprawach o wykroczenia z fotoradarów

- **Przepis** (art. 129g dodany ustawą DU/2010/1466, art. 1 pkt 7; ust. 5 w życiu po 30 dniach od ogłoszenia, według
  ELI od 31.12.2010, a ust. 1–3, czyli samo ujawnianie wykroczeń przez ITD, od 1.07.2011 według art. 12 pkt 2 tej
  ustawy; brzmienie ust. 5 bez zmian, tekst ujednolicony 2026-11-23): „5. Minister właściwy do spraw transportu,
  w porozumieniu z ministrem właściwym do spraw wewnętrznych i Ministrem Sprawiedliwości […] określi, w drodze
  rozporządzenia, wzory dokumentów stosowanych przez Głównego Inspektora Transportu Drogowego w postępowaniu,
  o którym mowa w ust. 2 pkt 2.” Ust. 2 pkt 2: GITD prowadzi czynności wyjaśniające, kieruje wnioski o ukaranie
  i oskarża przed sądem w sprawach o wykroczenia ujawnione przez stacjonarne urządzenia rejestrujące.
- **Brak rozporządzenia:** z 34 rozporządzeń od 2010 r. z „Transportu Drogowego” w tytule (także uchylonych
  i uznanych za uchylone) żadne nie dotyczy wzorów dokumentów w postępowaniu wykroczeniowym. Są: umundurowanie,
  legitymacje, odznaki, kursy, obrazy i dane utrwalone przez GITD (DU/2013/565, upoważnienie z art. 129h),
  wykroczenia, za które inspektorzy nakładają mandaty. Szukanie po „wzorów dokumentów … postępowaniu/wykroczeń”
  daje wzory MSWiA dla Policji i MS dla pouczeń, nie dla GITD. ELI nie ma aktu wykonawczego z podstawą art. 129g.
- **Ocena:** obligatoryjne upoważnienie niewykonane od 16 lat, przy procedurze, która działa od 2011 r.
  (CANARD). GITD stosuje własne wzory, ale ustawa wymaga ich ujednolicenia rozporządzeniem trzech ministrów.

### 19. (słabsze) Ustawa o przeciwdziałaniu narkomanii, art. 43 ust. 2: od 2005 r. sprawozdania do GIF reguluje tylko rozporządzenie z 2003 r. wydane do ustawy uchylonej

- **Przepis** (od tekstu pierwotnego, w życiu od 4.10.2005; ust. 2 bez zmian): „Minister właściwy do spraw zdrowia
  określi, w drodze rozporządzenia, szczegółowe warunki, tryb oraz terminy składania sprawozdań, o których mowa
  w ust. 1 […]”. Ust. 1 w obecnym brzmieniu obejmuje nie tylko posiadaczy zezwoleń, ale też SOP, Policję, Zespół
  Pomocy Humanitarno-Medycznej, zespoły ratownictwa i Rządową Agencję Rezerw Strategicznych; ust. 1a i 1b dodano
  później.
- **Rozporządzenie tymczasowe:** Rozporządzenie MZ z 13.01.2003 r. (DU/2003/325) zostało wydane na podstawie art. 30
  ust. 2 ustawy z 1997 r. Art. 89 ustawy z 2005 r. utrzymuje akty wykonawcze wydane m.in. na podstawie art. 30
  ust. 2 starej ustawy „do dnia wejścia w życie przepisów wydanych na podstawie […] art. 43 ust. 2”, bez terminu
  końcowego. Rozporządzenia z art. 43 ust. 2 nigdy nie wydano. DU/2006/1216 ma podstawę w art. 41 ust. 5, a inne
  rozporządzenia MZ z „odurzających/psychotropowych/prekursorów” w tytule mają inne podstawy. ISAP pokazuje DU/2003/325
  jako „obowiązujący”.
- **Ocena:** od 21 lat jedynym aktem jest rozporządzenie z pojęciami starej ustawy („prekursorów grupy I-R”, „słomy
  makowej”). Obejmuje ono tylko trzy rodzaje działalności objętej zezwoleniem i nie obejmuje podmiotów dopisanych
  do ust. 1 później. Słabsze, bo luka jest formalnie zamknięta przepisem przejściowym bez terminu.

### 20. (słabsze) Prawo przewozowe, art. 41 ust. 3 i 4: od 17.12.2016 brak rozporządzeń o właściwościach opakowania (drogowy i kolejowy oraz żegluga śródlądowa)

- **Przepis** (ust. 2–4 w brzmieniu z DU/2016/1954, art. 2 pkt 8, w życiu od 17.12.2016): nadawca oddaje rzeczy
  wymagające opakowania „w opakowaniu określonym w przepisach o normalizacji, a w razie braku przepisów w tym
  zakresie – w sposób określony w przepisach wydanych na podstawie ust. 3 i 4”. Ust. 3: minister właściwy do spraw
  transportu „określi, w drodze rozporządzenia, w zakresie transportu drogowego i kolejowego, właściwości
  opakowania […]”. Ust. 4 to samo dla ministra żeglugi śródlądowej.
- **Brak rozporządzenia:** ELI wylicza 44 akty wykonawcze Prawa przewozowego. Obowiązujące to rozkłady jazdy
  (DU/2012/451), rzeczy powodujące trudności przy przewozie koleją (DU/2006/746, art. 56), stan przesyłek
  i reklamacje (DU/2006/266 z DU/2017/2406, art. 79) i opłaty dodatkowe (DU/2005/117). Żadne nie dotyczy opakowań.
  W tytułach od 2016 r. „opakowa” występuje tylko w aktach o odpadach, akcyzie i materiale siewnym. Detektor oznaczył
  tylko ust. 4; ust. 3 odrzucił przez fałszywe dopasowanie do DU/2006/746 (wynik 0,25).
- **Ocena:** dwa obligatoryjne upoważnienia niewykonane od 10 lat. Słabsze, bo rozporządzenie działa tylko
  „w razie braku” przepisów o normalizacji: Polskie Normy są dobrowolne, więc ten warunek jest w praktyce stale
  spełniony, a odesłanie prowadzi donikąd.

### 21. Ustawa o Polskiej Agencji Kosmicznej, art. 3a ust. 6: od 20.07.2019 brak rozporządzenia o warunkach i trybie udzielania wsparcia przez Agencję (znalezione 11.12.2026 przy porównaniu Snap–Jev)

- **Przepis** (art. 3a dodany ustawą DU/2019/1248, art. 1 pkt 3, w życiu od 20.07.2019; t.j. DU/2020/1957):
  „6. Minister właściwy do spraw gospodarki określi, w drodze rozporządzenia, szczegółowe przeznaczenie oraz
  szczegółowe warunki i tryb udzielania wsparcia przez Agencję (…)”. Ust. 1–5: Agencja „może udzielać wsparcia”
  (prace B+R, innowacyjność, szkolenia, doradztwo, targi) jako pomoc publiczna w ramach wyłączeń grupowych, de minimis
  albo pomoc niestanowiąca pomocy publicznej.
- **Brak rozporządzenia:** ELI wymienia przy ustawie tylko rozporządzenia o statucie (DU/2015/861, DU/2021/2248,
  DU/2025/1890); wyszukiwanie po tytułach („Agencji Kosmicznej”, „Agencję Kosmiczną”) nie daje żadnego innego
  rozporządzenia. Upoważnienie obligatoryjne („określi”).
- **Jak znalezione:** pozycja była na liście D5 (triage Jev: „standing”, p=0,99), ale nie trafiła do ręcznego czytania;
  wyszła przy przeglądzie pozycji bez etykiety po porównaniu Snap–Jev (docs/research/snap_vs_jev.md).
- **Ocena:** luka od dnia wejścia w życie, ponad 7 lat. Pomoc publiczna w ramach wyłączeń grupowych zwykle wymaga
  krajowej podstawy (programu albo rozporządzenia), więc bez rozporządzenia wsparcie z art. 3a jest w praktyce
  ograniczone; czy Agencja go udziela i na jakiej podstawie, nie ustalaliśmy.

## Obserwacje (sprawdzone, ale nie defekty albo jeszcze nie)

- **Pozycje D5 bez etykiety, przejrzane 11.12.2026 wieczorem (po porównaniu Snap–Jev):** poza #21 bez nowych luk.
  Agencja Mienia Wojskowego art. 40 (jest DU/2016/1745 o gospodarce finansowej AMW), SOP art. 2 ust. 3 (jest
  DU/2018/286). Prowizoria bez terminu (klasa „indefinite” z D7, zwykła praktyka): rybołówstwo morskie art. 3
  (granice wód do celów rybołówstwa nadal według rozporządzenia MRiRW z 2004 r., DU/2004/1824, zachowanego przez
  art. 140 bez terminu od 2015 r.), PGG art. 113 ust. 15 (dopuszczanie wyrobów w zakładach górniczych nadal według
  rozporządzenia RM z 2004 r., DU/2004/1003, zachowanego przez art. 224 od 2012 r.). Snap z pełnym tekstem ustawy
  potwierdził wszystkie 6 pozycji, które Jev uznał za jednorazowe, więc Jev niczego tam nie zgubił.

- **Przegląd 63 „nigdy” (2026-12-10), pozycje nieopisane wcześniej.** Poza #15–#17:
  - **Za świeże albo jeszcze nie w życiu:** ochrona żeglugi art. 25d ust. 2 (katalog zagrożeń dla CBM, od
    4.07.2026), KSC art. 36d (ocena bezpieczeństwa przez CSIRT, DU/2026/252, od 3.04.2026), cudzoziemcy art. 113a
    ust. 7 (DU/2026/203, od 5.03.2026), żłobki art. 47s (DU/2026/1123, w życiu od 1.01.2028), finanse publiczne
    art. 286s (KSAP, od 27.05.2026), prawa pacjenta art. 30b ust. 9 (od 1.07.2026), związek metropolitalny
    pomorski art. 44 ust. 3 (2026), KSO art. 26 ust. 8 (zmieniony 11.08.2026), KRZ art. 12a ust. 4 (od 23.08.2025;
    obserwacja). OZE art. 54b ust. 3 (wzór sprawozdania odbiorcy przemysłowego, DU/2024/1847): pierwsze sprawozdanie
    przypada najwcześniej 31 stycznia roku n+2, więc wzór nie był jeszcze potrzebny.
  - **Upoważnienia warunkowe** („w przypadku wydania przez Komisję aktu…”, „w przypadku siły wyższej”, „w razie
    zagrożenia…”, „w przypadku gdy Rada Ministrów przyjmie plan…”, „gdy przepisy UE ustalą inne obowiązki”, „gdy
    wielkość wyrobu wina zostanie przekroczona”, mechanizm korygujący przy przekroczeniu limitu wydatków):
    wyroby tytoniowe art. 7d ust. 6 i 10, jakość handlowa art. 4 ust. 5, finansowanie infrastruktury transportu
    art. 6 ust. 2, system zarządzania emisjami art. 16 ust. 1, rynek rybny art. 62 ust. 7, wyroby winiarskie
    art. 31, powiadamianie ratunkowe art. 35 ust. 4, Plan Strategiczny WPR art. 75 ust. 2, udostępnianie informacji
    o środowisku art. 103a ust. 2 (rozporządzenie wskazujące konkretną inwestycję). Brak aktu nie jest wadą, dopóki
    warunek nie zaszedł.
  - **Dalsze sprawdzenie (2026-12-11):** narkomania art. 43 ust. 2 → #19, PoRD art. 129g ust. 5 → #18, Prawo
    przewozowe art. 41 ust. 4 (razem z ust. 3) → #20. Odrzucone:
    - ARiMR art. 40 ust. 2: przepis bezprzedmiotowy, nie luka. Od 1.09.2017 akcje i udziały ARiMR w spółkach przejął
      z mocy prawa KOWR (DU/2017/624 art. 46 ust. 5), więc Agencja nie ma czego zbywać. Art. 40 ust. 1–2 stoi w
      ustawie bez zmian, choć ta sama ustawa (art. 34) nowelizowała ustawę o ARiMR. To obserwacja o martwym
      przepisie.
    - organizacje pracodawców art. 2¹ ust. 5: wykonane rozporządzeniem DU/2019/456 („Na podstawie art. 21 ust. 5”,
      czyli art. 2¹ bez indeksu górnego). Artefakt dopasowania.
    - KRK art. 12c ust. 4 (odciski z AFIS dla ECRIS-TCN): dodany ustawą DU/2026/421, w życiu w 2026 r. Za świeże.
    - rybołówstwo morskie art. 71 ust. 2: upoważnienie warunkowe („w przypadku gdy dla danego gatunku nie zostały
      [współczynniki] ustalone” w przepisach UE). Coroczne rozporządzenia o współczynnikach dotyczą wymiany kwot
      (inna podstawa).
  - **Przepisy dawno wyczerpane:** ustawa z 1957 r. o nieruchomościach na Ziemiach Odzyskanych, ustawy z 1990 r.
    o zwrocie majątku i o jednostkach gospodarki uspołecznionej (obligacje, komisja), COVID art. 15zzzzba ust. 14.

- **Prawo lotnicze, art. 156k (strefy geograficzne dla dronów).** Dział o strefach geograficznych dodała ustawa
  DU/2025/179, w życie 27.02.2025. Art. 156k: minister „określi, w drodze rozporządzenia” rodzaje stref,
  warunki korzystania z nich, elementy wniosków oraz tryb ich rozpatrywania i rozliczania opłat. Z tego
  rozporządzenia korzystają art. 156h (termin złożenia wniosku, przypadki wymagające opinii Prezesa ULC)
  i art. 156j (opłaty ustawowe z załącznika nr 7). Po 21 miesiącach rozporządzenia brak; w latach 2025–2026 o dronach
  wydano tylko DU/2025/1485 (OC) i DU/2026/1184 (certyfikaty pilotów). Art. 28 ust. 2 ustawy z 2025 r.: do czasu
  wydania tych przepisów PAŻP wyznacza strefy „na podstawie przepisów dotychczasowych”, bez terminu. To wzorzec #12,
  ale świeży; wrócić w 2027 r.
- **Ustawa o rezerwach strategicznych, art. 24** (do obserwacji). Od 4.07.2026 (DU/2026/815) procedurę
  udostępniania rezerw określa rozporządzenie MSWiA. Art. 38 tej ustawy utrzymuje dotychczasową procedurę najdłużej
  6 miesięcy, czyli do ok. 4.01.2027. Rozporządzenia jeszcze nie ma; sprawdzić po tej dacie.
- **Ustawa o grach hazardowych, art. 57 ust. 2–4 (e-Koncesje).** Przepisy dodała ustawa DU/2022/1301 (art. 13),
  w życie 7.07.2022. Wnioski koncesyjne „mogą być składane” przez system e-Koncesje, a minister finansów „określi,
  w drodze rozporządzenia” zakres i warunki korzystania z tego systemu. Rozporządzenia brak. Art. 27 tej ustawy każe
  ogłosić w „Monitorze Polskim” termin uruchomienia usługi, a takiego obwieszczenia nie znalazłem (są analogiczne dla
  e-Urzędu Skarbowego, MP/2022/1113 i MP/2023/15). Kanał jest fakultatywny i najpewniej w ogóle nie ruszył, więc to
  martwy przepis od 4,4 roku, a nie luka blokująca uprawnienie.

- **Ustawa o Krajowej Sieci Onkologicznej (DU/2023/650), art. 17 ust. 2: wskaźniki jakości opieki onkologicznej.**
  - W pierwotnym brzmieniu (od 20.04.2023) art. 17 miał trzy obligatoryjne upoważnienia: ust. 2, 3 i 4 (wskaźniki
    dla poziomów zabezpieczenia oraz kluczowe wskaźniki). Do 11.08.2026 nie wydano rozporządzenia na żadnej z tych
    podstaw (ELI: brak aktu wykonawczego do art. 17, brak tytułu z „wskaźników jakości opieki onkologicznej”).
  - Ustawa z 3.07.2026 (DU/2026/1007, w życie 11.08.2026) scaliła je w jedno upoważnienie w ust. 2. Nowy art. 50
    przesunął pierwsze obliczenie wskaźników na rok 2027, z terminem do 30.04.2028.
  - Obecne upoważnienie ma więc 4 miesiące, a rozporządzenie jest potrzebne dopiero na rok 2027. Nie zaliczamy tego
    do defektów. Odnotowujemy tylko, że przez ponad trzy lata system oceny jakości KSO nie miał wskaźników.
  - Przy okazji: DU/2026/1007 zamieniła „art. 17 ust. 4” na „art. 17 ust. 2” w art. 29 pkt 5 i art. 35 ust. 2, ale
    nie w art. 49. Art. 49 to przepis epizodyczny (pierwsze propozycje Rady w ciągu 2 miesięcy od powołania Rady
    pierwszej kadencji), już wyczerpany, więc pominięcie nie ma skutków. To jednak dobry przykład pominiętego
    „rodzeństwa” przy nowelizacji (por. D3 #16).
- **Ustawa o pracy na morzu, art. 18 ust. 7 (audyty agencji pośrednictwa pracy marynarzy):**
  - Rozporządzenie MGMiŻŚ z 26.02.2016 (DU/2016/304) wydano na podstawie art. 18 ust. 7.
  - ELI uznaje je za uchylone z dniem 23.09.2021 w wyniku ustawy DU/2021/1653. Ta ustawa w art. 18 zmieniła tylko
    zdanie pierwsze ust. 3 (kwalifikacje audytorów). Upoważnienia w ust. 7 nie ruszyła i nie ma przepisu
    przejściowego o przepisach wykonawczych.
  - Nowego rozporządzenia nie ma (ELI: „agencji zatrudnienia”, „marynarzy”, „pośrednictwa pracy”).
  - Możliwe są dwa odczyty i z samych dokumentów nie da się ich rozstrzygnąć:
    - ISAP błędnie uznał rozporządzenie za uchylone, więc ono obowiązuje, a błąd jest w metadanych;
    - rozporządzenie wygasło z powodu sprzeczności z nowym ust. 3, a wtedy od ponad 5 lat brakuje aktu
      z obligatoryjnego upoważnienia.
  - W obu wypadkach dyrektor urzędu morskiego wydaje dokument na wzorze, którego obowiązywanie jest niepewne.
- **Prawo farmaceutyczne art. 21 ust. 8 i 9 (dokumentacja i wnioski dla homeopatycznych produktów leczniczych
  w procedurze uproszczonej):**
  - Rozporządzenie z art. 21 (DU/2003/996) ISAP uznaje za uchylone od 1.01.2013, w wyniku ustawy deregulacyjnej
    DU/2012/1342.
  - Nowego na podstawie art. 21 nie wydano, ale materię regulują rozporządzenia z innych podstaw:
    - DU/2014/732 (podstawa art. 10 ust. 7) wprost obejmuje dokumentację z „art. 21 ust. 3 pkt 1–3a ustawy”;
    - DU/2014/104 (podstawa art. 9 ust. 2) zawiera we wzorze wniosku pozycję „zgodnie z art. 21 ustawy”.
  - Upoważnienia z art. 21 ust. 8–9 są więc martwe, a materia jest uregulowana na innej podstawie. To nie luka.
    Czy rozporządzenia nie wykraczają poza swoje upoważnienia, musiałby ocenić prawnik.
- **Ustawa zasiłkowa art. 61 ust. 3 (wzór zaświadczenia płatnika składek):**
  - Rozporządzenie „w sprawie określenia dowodów…” (DU/2012/444) ISAP uznaje za uchylone od 1.01.2016, po reformie
    DU/2015/1066.
  - Nowego wzoru na podstawie art. 61 ust. 3 nie wydano. Zaświadczenie płatnika reguluje obecnie rozporządzenie
    z art. 61b ust. 6 (DU/2026/1316, § 3 i załączniki 2–3), które określa jego treść, a nie wzór.
  - Upoważnienie z art. 61 ust. 3 jest martwe, a materia uregulowana na innej podstawie. Nie badaliśmy stanu
    pomiędzy 2016 a 2026 r.
- **Zaopatrzenie emerytalne funkcjonariuszy (DU/1994/214) i żołnierzy (DU/1994/36), art. 28 ust. 3:**
  - Oba art. 28 przyznają emerytom „prawo do bezpłatnych świadczeń leczniczych (…) ze służby zdrowia podległej”
    MSW albo MON. Ust. 3 nakazuje wydać rozporządzenie o zasadach i trybie.
  - Art. 170 pkt 26 i 27 ustawy o powszechnym ubezpieczeniu zdrowotnym (DU/1997/153, od 1.01.1999) stanowi, że
    „Tracą moc w zakresie uregulowanym ustawą przepisy” m.in. art. 28 obu ustaw.
  - ISAP oznacza rozporządzenia wykonawcze (DU/1995/230; DU/1995/15 i DU/1996/321) jako „nieobowiązujący –
    uchylona podstawa prawna”. Pierwsze od 1.01.1999, dwa pozostałe od 1.07.2005 (DU/2003/1750).
  - Tymczasem art. 28 w pełnym brzmieniu stoi w tekstach jednolitych. To klasyczny skutek derogacji „w zakresie
    uregulowanym”: czytelnik tekstu jednolitego nie widzi, że przepis od 27 lat nie działa. Nie luka, ale
    pozostałość do uprzątnięcia.
- **Ustawa o zawodzie psychologa z 2001 r. (DU/2001/763):**
  - Przez 25 lat nie wydano żadnego z jej rozporządzeń (art. 4 ust. 4, art. 8 ust. 9, art. 15 ust. 2,
    art. 16 ust. 6). ELI nie zna ani jednego aktu wykonawczego tej ustawy.
  - Ustawodawca rozwiązał problem nową ustawą z 23.01.2026 (DU/2026/187). Jej art. 160 uchyla ustawę z 2001 r.,
    a większość przepisów wchodzi w życie po 2 latach i 3 miesiącach od ogłoszenia (18.02.2026).
  - To znany przypadek „martwej ustawy”, już naprawiany. Nie zaliczamy go do znalezisk.

## Odrzucone po weryfikacji

- D7 (przebieg 2, 5282 źródła): ustawa o cenach energii 2023–2025 (DU/2022/2243), art. 23 ust. 3 (limit ceny dla
  wytwórców). Art. 47 ustawy DU/2023/1681 utrzymał rozporządzenie DU/2022/2284 na 24 miesiące. Nowego aktu nie
  wydano, a ISAP podaje „uznany za uchylony” 2.09.2025. Przedłużenie z DU/2026/900 objęło tylko przepisy Prawa
  energetycznego w art. 47 ust. 1a. Mimo to nie jest to luka: obowiązek odpisu na Fundusz obejmuje okres od
  1.12.2022 do 31.12.2023 (art. 39), więc mechanizm był wyczerpany przed wygaśnięciem rozporządzenia.
- **Prawo o aktach stanu cywilnego art. 144 ust. 7 (wzór karty zgonu):** art. 144 ust. 3–7 obowiązywał „do dnia
  1 stycznia 2024 r.”, więc jest wyczerpany. Wzór karty zgonu wydano na podstawie art. 11 ust. 4c ustawy
  o cmentarzach (DU/2023/2734). Detektor przepisów wygasłych nie rozpoznaje formuły „Do dnia … r.”.
- **Ustawa o cudzoziemcach art. 148a ust. 2:** przepis jest w trakcie zmiany. W tekście ujednoliconym stoi
  w nawiasie [ ], zmiana wchodzi w życie z dniem określonym w komunikacie (DU/2025/1794), a nowe upoważnienie jest
  w art. 64a ust. 12. Stare rozporządzenie (DU/2019/1847) utraciło moc 27.04.2026. Nowe (DU/2026/686, podstawa
  art. 64a ust. 12) obowiązuje od 27.05.2026. Luka trwała najwyżej miesiąc i jest zamknięta.
- **Ustawa o biokomponentach art. 30b ust. 6:** rozporządzenie istnieje (DU/2025/1618, w życie 31.01.2026). Jego
  tekst mówi „Na podstawie art. 30b ust. 6”, ale ELI indeksuje je jako „art. 36b ust. 6”. To błąd metadanych ISAP,
  nie luka; `m1_preamble.py` wychwyci go przy pełnym przebiegu.
- **Prawo ochrony środowiska art. 112b, KAS art. 177 ust. 2, ustawa o ofercie publicznej art. 81:** rozporządzenia
  istnieją, ale ELI źle wskazuje ich podstawę. Szczegóły w sekcji niżej.
- **Ustawa o ZPHM art. 8 ust. 8:** rozporządzenie istnieje (DU/2023/1913, „Na podstawie art. 8 ust. 8 ustawy …
  o Zespole Pomocy Humanitarno-Medycznej”). DU/2026/160 zmieniła tylko organ (Prezes Rady Ministrów → minister
  zdrowia), a zmiana samego organu nie powoduje utraty mocy rozporządzenia. ELI wskazuje jako podstawę ustawę
  zmieniającą DU/2023/1717 zamiast ustawy o ZPHM.
- **Ustawa o ZSEE art. 124 ust. 7:** cały art. 124 to przepis przejściowy „do czasu utworzenia rejestru” BDO,
  a ust. 8 sam ogranicza czas obowiązywania rozporządzenia do tego momentu. Przepis jest wyczerpany. Detektor nie
  rozpoznaje formuły „do czasu …” (poprawka w filtrze).
- **Ustawa o Policji art. 116a ust. 3:** rozporządzenie DU/2007/707 obowiązuje (tekst jednolity DU/2023/863). ELI
  nadaje mu status „akt objęty tekstem jednolitym”, a detektor nie liczył tego statusu jako obowiązującego.
  Poprawione w `LIVE`.
- **Ustawa o kierujących pojazdami art. 138b ust. 2:** jednorazowe przeniesienie danych do centralnej ewidencji
  kierowców w terminie z komunikatu ministra. To przepis epizodyczny, już wyczerpany.
- **Przepisy wprowadzające KPK art. 12 pkt 9:** cały art. 12 obowiązywał „Do dnia wejścia w życie art. 647
  i art. 650 § 3 Kodeksu postępowania karnego”, a te weszły w życie 1.01.2009 (art. 1 § 2). Przepis jest
  wyczerpany.
- **Emerytury FUS art. 89 ust. 5, finanse publiczne art. 286h ust. 11, odpady art. 237c ust. 2, ustawa o ochronie
  danych osobowych art. 49 ust. 3, ustawa o kolejnym dodatkowym świadczeniu (DU/2023/1407) art. 6 ust. 3:**
  rozporządzenia wydano (np. DU/2026/1018, DU/2026/1635, DU/2019/513, DU/2019/164, DU/2026/1092). ELI nadaje im
  status „akt jednorazowy”, a detektor nie liczył go jako obowiązującego. Poprawione w `is_live`.
- **Ustawa o cenach energii (DU/2022/2243) art. 23 ust. 3 (limit ceny dla wytwórców):** rozporządzenie DU/2022/2284
  utraciło moc 2.09.2025. To skutek art. 47 ust. 3 ustawy DU/2023/1681: przepisy wykonawcze zachowują moc nie dłużej
  niż 24 miesiące, a nowych nie wydano. Ale art. 39 ogranicza obowiązek odpisu do okresu od 1.12.2022 do 31.12.2023,
  a ostatnie rozliczenia (art. 28b) przypadały do 30.04.2025. Upoważnienie jest wyczerpane, więc to nie luka.
- **Ustawa o zarządzaniu kryzysowym art. 6ze ust. 4, 6zp ust. 3, 6zv ust. 4, 6zza ust. 10:** przepisy o podmiotach
  krytycznych dodała ustawa DU/2026/815, w życie 4.07.2026. Upoważnienia mają 5 miesięcy, za mało na zarzut.
- **Prawo energetyczne, art. 11 ust. 6 i 6a oraz art. 11zh ust. 1** (kandydat D7 „zombie”): art. 47 ust. 1 ustawy
  DU/2023/1681 (w życie 7.09.2023) utrzymywał rozporządzenia DU/2021/2209 i DU/2022/234 najdłużej 36 miesięcy,
  czyli do 7.09.2026, a następców nie wydano. Ale art. 5 ustawy DU/2026/900 (w życie 21.07.2026, przed upływem
  terminu) wyjął te przepisy z ust. 1 i dodał ust. 1a z terminem 60 miesięcy, do 7.09.2028. Stare rozporządzenia
  obowiązują. Wniosek: D7 sprawdza teraz także nowelizacje samego przepisu przejściowego (klasy `*?amended`).

- **Przegląd luk D7 (10.12.2026, 24 pozycje „gap”), wszystkie odrzucone albo znane:**
  - **PoRD art. 7 ust. 3a (znaki i sygnały drogowe):** art. 27 ustawy DU/2022/1768 utrzymywał rozporządzenia
    DU/2002/1393 i DU/2003/2181 „nie dłużej niż do dnia 20 września 2026 r.”. Art. 8 ustawy DU/2026/982 (w życie
    14 dni po ogłoszeniu, przed tą datą) zamienił datę na 31.12.2028. D7 tego nie wykrył przez błąd o jeden znak
    przy ustalaniu numeru artykułu (poprawione).
  - **Rozporządzenie wydane, ISAP nie zna podstawy** (preambuła cytuje właściwy przepis):
    - drogi publiczne art. 13l ust. 2 (DU/2021/1029);
    - finansowanie zadań oświatowych art. 74 ust. 3 (DU/2025/1479);
    - biokomponenty art. 30b ust. 6 (DU/2025/1618);
    - gry hazardowe art. 88 ust. 6 (DU/2017/2029, ISAP podaje „art. 88 ust. 8”);
    - Straż Graniczna art. 9 ust. 1d (DU/2018/284);
    - POŚ art. 112b (DU/2020/1018);
    - SW art. 119 ust. 4 (DU/2018/2248, potem zastąpione).
  - **Wydane i wyczerpane:** kierujący art. 136 ust. 5 (DU/2016/1151, jednorazowe przekazanie kopii wpisów).
  - **Upoważnienie przejściowe, warunek ustał:** ZSEE art. 124 ust. 7 („do czasu utworzenia rejestru” z ustawy
    o odpadach; BDO działa od 2018 r.).
  - **Za wcześnie lub moot:**
    - kierujący art. 124 ust. 10 (wymiana praw jazdy dopiero w latach 2028–2033; pkt 2 o rozbieżnościach jest
      słabą obserwacją);
    - Prawo wodne art. 251 ust. 6 (wykaz stanowisk z mundurem, termin minął 1.07.2026, 5 miesięcy temu);
    - spis powszechny art. 41 ust. 3 (spis zakończony).
  - **Upoważnienia fakultatywne lub warunkowe:**
    - VAT art. 146d;
    - baterie art. 121 ust. 2;
    - Prawo celne art. 96 ust. 5;
    - Prawo przewozowe art. 15 ust. 4;
    - zakażenia art. 46a;
    - COVID art. 15ggb i 15zt.
  - **Znane:** #2, #4, #5, #7.

## Błędy metadanych ISAP wykryte przy D5

Preambuła („Na podstawie …”) w Dzienniku Ustaw jest wiążąca. Pole ELI „Podstawa prawna z art.” wskazuje inny akt
albo nic:

| Rozporządzenie | ELI: podstawa | Preambuła |
|---|---|---|
| DU/2018/641 (KAS: badania psychofizjologiczne, testy) | DU/2018/641 art. 177 ust. 2, czyli samo siebie | art. 177 ust. 2 ustawy o KAS (DU/2016/1947) |
| DU/2020/1018 (wskaźnik hałasu LDWN) | brak | art. 112b Prawa ochrony środowiska (DU/2001/627) |
| DU/2022/1134 (wzory wezwań) | DU/2021/1083 art. 81, czyli rozporządzenie lotnicze | art. 81 ustawy o ofercie publicznej, t.j. Dz. U. z 2021 r. poz. **1983**: cyfra 9→0 |
| DU/2023/1913 (wynagrodzenia członków ZPHM) | DU/2023/1717 art. 8 ust. 8, czyli ustawa zmieniająca | art. 8 ust. 8 ustawy o ZPHM (DU/2022/1095) |
| DU/2025/1618 (sprawozdanie kwartalne NCW) | DU/2006/1199 art. **36b** ust. 6 | art. **30b** ust. 6 ustawy o biokomponentach |

Do tego dochodzi błąd statusu. Bazowe rozporządzenie DU/2007/707 (pomoc finansowa dla policjantów, art. 116a ust. 3
ustawy o Policji, t.j. DU/2023/863) ma w ELI status „akt objęty tekstem jednolitym”. Ten status ELI nadaje prawie
wyłącznie rozporządzeniom zmieniającym. W próbce 1376 takich aktów oznaczonych IN_FORCE był to jedyny akt bazowy.
Pobranie listy aktów obowiązujących pomijało ten status. D5 liczy go teraz jako obowiązujący tylko dla aktów, które
nie są zmieniające (`is_live` w `d5_unimplemented.py`).

Wniosek dla metody: D5 oparty wyłącznie na metadanych ELI daje fałszywe „luki”. Przy pełnych danych trzeba
krzyżować go z preambułami (`m1_preamble.py`).
