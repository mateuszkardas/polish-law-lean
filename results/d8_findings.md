# D8: odesłania obowiązujących ustaw do aktów UE, które już nie obowiązują (2026-12-11)

## Metoda

1. `tools/d8_eu_refs.py extract`: każde cytowanie rozporządzenia, dyrektywy lub decyzji UE w aktualnym tekście
   1176 obowiązujących ustaw (lista z `dane/indeks.csv` Nomystrii, CC0) → numer CELEX. 6696 cytowań, 1184 akty UE.
   Cytowania wewnątrz tytułu innego aktu UE („…oraz uchylające dyrektywę 95/46/WE”) są oznaczane i pomijane,
   także po dacie publikatora (pierwsze „Dz. Urz.” po cytacie z rokiem późniejszym niż akt = tytuł nowszego aktu).
2. `status` i `successors`: EUR-Lex (CELLAR SPARQL): czy akt obowiązuje, data końca mocy, akt uchylający.
3. `flags`: 654 cytowania aktów UE, które przestały obowiązywać, w nieuchylonych przepisach (268 par ustawa–akt UE).
4. `tools/d8_triage.py`: lokalny Qwen (0 $) dzieli je na: historyczne/przejściowe (celowe), działające (stosują
   wygasły akt jak obowiązujący), tytuł lub lista. `tools/d8_history.py`: kiedy cytowanie weszło do ustawy
   (tekst ogłoszony + nowelizacje z cache). `tools/d8_worklist.py` → `results/d8_worklist.md` (lista do czytania).

Ważne dla oceny skutku: akty UE, które uchylają poprzedników, zwykle mówią, że odesłania do aktu uchylonego
„traktuje się jako odesłania do niniejszego rozporządzenia” (np. art. 22 ust. 2 rozporządzenia 2019/1148).
Takie odesłanie w polskiej ustawie nie jest więc puste, tylko nieaktualne: czytelnik musi sam znaleźć następcę
i tabelę korelacji, a ustawa nie odpowiada na zmiany merytoryczne w nowym akcie.

## Skala (przed czytaniem, wg triage Qwena)

Po odfiltrowaniu ustaw zmieniających i przepisów nowelizujących: **364 przepisy w 74 ustawach** odsyłają jak do
obowiązującego do **104 aktów UE**, które przestały obowiązywać (139 par). Mediana: 3 lata od wygaśnięcia, 50 par
ponad 5 lat, 26 ponad 10 lat. To są kandydaci: model myli się w obie strony (np. stare ustawy jednorazowe), więc
liczby podajemy jako wstępne. Przeczytane i opisane są tylko pozycje poniżej.

## Zestawienie (stan 11.12.2026, 15:30)

30 pozycji po przeczytaniu przepisu i sprawdzeniu aktu UE w CELLAR (numery do #31; #9 i #15 to jedna sprawa).
Kolumna „Sankcja” mówi, czy na odesłaniu stoi przepis karny albo kara pieniężna. Kolumna „Korelacja” mówi, czy
akt uchylający każe czytać stare odesłania przez tabelę: „tak” łagodzi problem, „częściowo” znaczy, że część
powołanych przepisów nie ma odpowiednika.

| # | Ustawa, przepis | Akt UE (koniec mocy) | Sankcja | Korelacja |
|---|---|---|---|---|
| 1 | Sieć Badawcza Łukasiewicz art. 34k (dodany w 2023 r.) | 966/2012 (31.12.2018) | nie | nie badano |
| 2 | Obligacje art. 15; Kodeks morski art. 354 | 44/2001 (10.01.2015) | nie | tak |
| 3 | Przeciwdziałanie narkomanii art. 35, 40 (brzmienie z 2015 r.) | 1277/2005 (30.06.2015) | nie | nie badano |
| 4 | Prawo celne art. 67 ust. 4 (brzmienie z 2016 r.) | 1225/2009 (20.07.2016) | nie | tak, ten sam numer |
| 5 | Prekursory materiałów wybuchowych; Policja 145j; IH | 98/2013 (1.02.2021) | tak, karny art. 12–13 | tak, ale zmieniony zakres |
| 6 | Ochrona roszczeń pracowniczych art. 2, 6, 7, 17 | 1346/2000 (26.06.2017) | nie | nie badano |
| 7 | Prawo farmaceutyczne art. 2 pkt 13 | 2377/90 (6.07.2009) | nie | nie badano |
| 8 | Bezpieczeństwo żywności art. 3 ust. 3 pkt 17 | 258/97 (1.01.2018) | nie | nie badano |
| 10 | F-gazy i SZWO (cała ustawa); zapobieganie zanieczyszczaniu morza | 1005/2009, 517/2014 (11.03.2024) | tak, karny art. 52; kara dla armatora | tak |
| 11 | Ochrona cudzoziemców (Dublin, Eurodac); cudzoziemcy; SIS/VIS | 604/2013, 603/2013 (1.07.2026; CELLAR: 11.06.2026) | nie | częściowo |
| 12 | Prawo lotnicze, PAŻP | 551/2004 (1.12.2024), 549 i 550/2004 (2.12.2026), 552/2004 | tak, kary pieniężne art. 209c | częściowo |
| 13 | Giełdy towarowe art. 55d, 58a–59c | 1031/2010 art. 37–42 (2019) | tak, karny do 8 lat | częściowo |
| 14 | Oznaczenia geograficzne (DU/2023/588) | 1151/2012, skreślenia w 2019/787 (13.05.2024) | nie | częściowo |
| 15 | Drogi publiczne, elektromobilność, specustawa (TEN-T) | 1315/2013 (18.07.2024) | nie | tak, ale nowe mapy |
| 16 | Prawo farmaceutyczne, dawny tryb weterynaryjny | 2001/82 (28.01.2022), 1999/468 (1.03.2011) | nie | nie badano |
| 17 | Zwierzęta domowe w podróży; IW art. 31 | 576/2013 (21.04.2026) | tak, grzywna art. 85 ust. 1a | częściowo (art. 34–35 bez odp.) |
| 18 | ARiMR art. 5 ust. 2 (drobne) | 70/2001 (2008) | nie | nie |
| 19 | Ochrona granicy, Straż Graniczna (Frontex, EUROSUR) | 2007/2004, 863/2007 (2016), 1052/2013 | nie | częściowo (863/2007 bez) |
| 20 | Prawo energetyczne (gaz) | 715/2009 (5.02.2025) | tak, kara art. 56 ust. 1 pkt 1e | tak |
| 21 | Bezpieczeństwo żywności, dział V (kontrole urzędowe) | 882/2004 (14.12.2019), 1881/2006 | tak, kara art. 103 ust. 1 pkt 6 | tak |
| 22 | Jakość handlowa art. 40 ust. 4; ochrona zwierząt 12j | 543/2008 (9.03.2026) | tak, wykroczenie | tak |
| 23 | Prawo energetyczne art. 56 ust. 1 pkt 40–41 (REMIT) | 1348/2014 (29.04.2026) | tak, kary pieniężne | ogólna, bez tabeli |
| 24 | Prawo lotnicze art. 128a–128c, 209l; PAŻP | 1034/2011, 1035/2011 (2.01.2020), 2096/2005 | tak, kara pieniężna | brak |
| 25 | UOKiK art. 32a, ADR art. 8, imprezy turystyczne art. 42 | 524/2013 (20.07.2025), platforma zlikwidowana | nie | nie dotyczy |
| 26 | Przeciwdziałanie praniu pieniędzy art. 4, 148 | 2015/847 (30.12.2024) | tak, kary administracyjne | tak, ale nowe obowiązki bez sankcji |
| 27 | Elektromobilność art. 68a ust. 1 pkt 3, 68e pkt 2 | 661/2009 (6.07.2022) | nie | ogólna, wskazuje inne definicje |
| 28 | Wytwarzanie i obrót bronią art. 44, 47e, 63, 84, 109 | 1106/2012 (1.01.2021) | tak, karny art. 135 | brak |
| 29 | Administrowanie obrotem z zagranicą art. 39a | 245/2001 (2008), następca 507/2008 (2016) | tak, kara 60 % wartości celnej | urwana na 2016/1237 |
| 30 | Międzynarodowe przemieszczanie odpadów, cała ustawa, art. 32 | 1013/2006 (stosowane do 21.05.2026) | tak, kary do 1 000 000 zł | tak (zał. XIII 2024/1157) |
| 31 | Rybołówstwo morskie art. 35–37, 79, 82 i in. (23 odesłania) | 404/2011 (10.01.2026, część do 2027–2028) | tak, punkty i cofnięcie licencji | brak |

Wzorce:
- nowelizacja tuż przed uchyleniem albo po nim wprowadza nowy akt punktowo, a stare odesłania zostawia obok
  (#17, #20, #22; nowy przepis z odesłaniem do aktu, którego uchylenie było już ogłoszone (#27) albo który już nie obowiązywał (#28));
- ustawy pokrewne są już dostosowane, a jedna zostaje (#21 wobec ustaw o IW, paszach i produktach pochodzenia
  zwierzęcego; #26 wobec ustawy o wymianie informacji podatkowych);
- sankcja opisana numerami artykułów uchylonego aktu (#5, #10, #13, #17, #20–#24, #26, #28–#31);
- akt uchylający bez korelacji (#24, #28, #31, #29 na drugim ogniwie), z klauzulą odczytu prowadzącą do innych przepisów (#27) albo likwidujący
  instytucję (#25).

## Przeczytane: odesłanie wpisane, gdy akt UE już nie obowiązywał

### D8 #1. Ustawa o Sieci Badawczej Łukasiewicz art. 34k pkt 1 lit. c: instrumenty finansowe „o których mowa w art. 2 lit. p rozporządzenia … (UE, EURATOM) nr 966/2012”

Art. 34k dodała nowelizacja DU/2023/1672 (ogł. 6.09.2023). Rozporządzenie finansowe 966/2012 uchyliło
rozporządzenie 2018/1046 (koniec mocy wg EUR-Lex 31.12.2018). Przepis z 2023 r. powołuje się więc na akt
uchylony pięć lat wcześniej. Definicja instrumentów finansowych jest dziś w art. 2 pkt 29 rozporządzenia
2018/1046 (a od 30.09.2024 w przekształconym 2024/2509).

### D8 #2. Ustawa o obligacjach (15.01.2015) art. 15: „z zastrzeżeniem przepisów rozporządzenia Rady (WE) nr 44/2001”

Ustawę uchwalono 15.01.2015 r., pięć dni po tym, jak rozporządzenie 44/2001 (Bruksela I) zastąpiło
rozporządzenie 1215/2012 (stosowane od 10.01.2015). Zastrzeżenie dotyczy jurysdykcji w sprawach z obligacji,
czyli spraw wszczynanych po wejściu ustawy w życie, do których stosuje się już 1215/2012. Brzmienie bez zmian.
To samo rozporządzenie wskazuje Kodeks morski art. 354 § 1 (wykonalność orzeczeń, w brzmieniu z 2012 r.).

### D8 #3. Ustawa o przeciwdziałaniu narkomanii art. 35 ust. 4 pkt 1 i 2, art. 40 ust. 2 pkt 1: warunki z „rozporządzenia Komisji (WE) nr 1277/2005”

Brzmienie nadała nowelizacja DU/2015/875 (ogł. 1.07.2015). Rozporządzenie 1277/2005 straciło moc 30.06.2015
(zastąpione rozporządzeniami 2015/1011 i 2015/1013). Warunki wydania zezwoleń na prekursory kategorii 1
odsyłają więc od pierwszego dnia do aktu, którego już nie było, i tak zostało od 11 lat.

### D8 #4. Prawo celne art. 67 ust. 4: odsetki od ceł antydumpingowych zwracanych na podstawie „art. 11 ust. 8 rozporządzenia Rady (WE) nr 1225/2009”

Brzmienie nadała nowelizacja DU/2016/1228 (ogł. 20.08.2016). Rozporządzenie 1225/2009 skodyfikowano
rozporządzeniem 2016/1036, które obowiązuje od 20.07.2016, miesiąc przed nowelizacją. Drobne: numeracja art. 11
ust. 8 w nowym akcie się nie zmieniła, a klauzula korelacyjna działa.

## Przeczytane: przepisy działające na akcie UE wygasłym od lat

### D8 #5. Ustawa o bezpieczeństwie obrotu prekursorami materiałów wybuchowych (DU/2016/669), także Policja art. 145j i Inspekcja Handlowa art. 3 ust. 1 pkt 2g: cała regulacja na rozporządzeniu 98/2013, uchylonym od 1.02.2021

Ustawa (tekst ujednolicony ze stanem 3.06.2019, ostatnia nowelizacja 2019) definiuje swoje pojęcia przez art. 3
rozporządzenia 98/2013, opiera system zgłoszeń na jego załącznikach I i II, a przepisy karne (art. 12: „wbrew
przepisom rozporządzenia (UE) nr 98/2013 wprowadza, posiada lub używa prekursor… podlegający ograniczeniom”,
art. 13: niezgłoszenie podejrzanej transakcji) odsyłają do niego wprost. Rozporządzenie 2019/1148 uchyliło je
od 1.02.2021 (art. 22 ust. 1) i każe traktować odesłania do niego jako odesłania do siebie (art. 22 ust. 2).
Żadna ustawa w korpusie nie cytuje rozporządzenia 2019/1148.

Zmiana nie jest tylko numerem: w 98/2013 kwas siarkowy był w załączniku II (tylko zgłaszanie podejrzanych
transakcji), w 2019/1148 jest w załączniku I (substancje niedostępne dla przeciętnego użytkownika powyżej 15 %),
a próg dla nitrometanu spadł z 30 % do 16 %. Zakres przepisu karnego art. 12 zmienił się więc wyłącznie przez
klauzulę unijną, bez zmiany ustawy. Nie oceniamy, czy taka konstrukcja spełnia wymogi określoności przepisu
karnego; opisujemy stan tekstu. (Źródło: teksty PL obu rozporządzeń z CELLAR, art. 22 i załączniki.)
- Orzecznictwo (sprawdzone 12.12.2026): Sąd Apelacyjny we Wrocławiu, 24.07.2025, II AKa 97/23 (SAOS 533127). Sąd okręgowy
  wyeliminował art. 12 z kwalifikacji prawnej jednego z czynów, bo przepis odsyła do uchylonego rozporządzenia 98/2013.
  Apelacja prokuratora (art. 22 ust. 2 rozporządzenia 2019/1148: odesłania do starego traktuje się jak do nowego) nie
  została w tej części uwzględniona: „Częścią dyspozycji jest tutaj konkretne rozporządzenia UE nr 98/2013, a nie norma
  blankietowa”, a art. 1 § 1 k.k. „nie może być interpretowany rozszerzająco”; „doszło do niedopatrzenia ustawodawcy,
  który nie dokonał stosownej zmiany ustawy, w reakcji na zmianę prawa unijnego. Nie można jednak koniecznej zmiany
  zastępować wykładnią”. Wada miała więc skutek w wyroku: brak przypisania przestępstwa z art. 12.

### D8 #6. Ustawa o ochronie roszczeń pracowniczych w razie niewypłacalności pracodawcy art. 2 ust. 1, art. 6 ust. 1 pkt 1 i 3, art. 7, art. 17 ust. 1 pkt 2: niewypłacalność „w rozumieniu art. 2 lit. a lub lit. c rozporządzenia Rady (WE) nr 1346/2000”

Rozporządzenie upadłościowe 1346/2000 zastąpiło 2015/848 od 26.06.2017. Art. 2 ust. 1 był aktualizowany
(odsyła już do Prawa przedsiębiorców w tekście jednolitym z 2025 r.), a odesłanie unijne zostało. Od niego zależy,
kiedy pracodawca zagraniczny jest „niewypłacalny” w rozumieniu ustawy, czyli kiedy pracownicy dostają świadczenia
z Funduszu.

### D8 #7. Prawo farmaceutyczne art. 2 pkt 13: „Maksymalny Limit Pozostałości – jest limit określony w art. 1 ust. 1 lit. b rozporządzenia Rady (EWG) nr 2377/90”

Definicja z nowelizacji DU/2006/1225. Rozporządzenie 2377/90 uchyliło rozporządzenie 470/2009 z dniem
6.07.2009, czyli 17 lat temu. (W tej samej ustawie: dyrektywa 2001/82/WE o weterynaryjnych produktach
leczniczych, zastąpiona rozporządzeniem 2019/6 od 28.01.2022, i dyrektywa 2003/94/WE o GMP, uchylona
od 31.01.2022; tych nie czytaliśmy jeszcze przepis po przepisie.)

### D8 #8. Ustawa o bezpieczeństwie żywności i żywienia art. 3 ust. 3 pkt 17: „nowa żywność – … do których ma zastosowanie rozporządzenie (WE) nr 258/97”

Rozporządzenie 258/97 zastąpiło 2015/2283 od 1.01.2018. Definicja ustawowa nadal wskazuje stary akt.

### D8 #9. (połączone z #15) Ustawa o drogach publicznych: TEN-T 1315/2013

Ta sama sprawa co #15, które ją rozszerza o dwie kolejne ustawy. Numer zostawiamy, żeby nie przenumerowywać
dalszych pozycji. W liczbach #9 i #15 liczymy jako jedną pozycję.

### D8 #10. Ustawa o substancjach zubożających warstwę ozonową oraz o niektórych fluorowanych gazach cieplarnianych (DU/2015/881): cała ustawa, łącznie z przepisem karnym art. 52, opiera się na rozporządzeniach 1005/2009 i 517/2014, uchylonych od 11.03.2024

- W tekście: 60 wzmianek o 1005/2009 i 91 o 517/2014, ani jednej o następcach 2024/590 i 2024/573. Triage
  Qwena uznał za operatywne 49 jednostek z 1005/2009 i 79 z 517/2014.
- Art. 52 ust. 1: „Kto, wbrew zakazom lub bez dochowania warunków, o których mowa w art. 4–13, art. 15, art. 17,
  art. 20 i art. 24 rozporządzenia (WE) nr 1005/2009, produkuje, przywozi, wywozi, wprowadza do obrotu lub
  stosuje substancje zubożające warstwę ozonową […], podlega grzywnie, karze ograniczenia wolności albo
  pozbawienia wolności do lat 2”. Oba nowe rozporządzenia mają klauzulę „odesłania do uchylonego rozporządzenia
  traktuje się jako odesłania do niniejszego rozporządzenia zgodnie z tabelą korelacji” (2024/590 art. 31,
  2024/573 art. 37). Według tabeli w załączniku VIII do 2024/590 przepisy z art. 52 rozchodzą się po innych
  numerach (art. 9 → 12, art. 13 → 9, art. 15 → 4 ust. 2, 5 ust. 2 i 13, art. 17 → 14, art. 20 → 19,
  art. 24 ust. 3 → 22 ust. 1). Część nie ma odpowiednika („–”): art. 5 ust. 3, art. 10 ust. 4–8, art. 11,
  art. 12 ust. 1–2, art. 24 ust. 1–2. Znamiona przestępstwa trzeba więc odtwarzać przez tabelę korelacji,
  a części zakazów już nie ma. Nowe zakazy 2024/590 nie mają w ustawie sankcji.
- 2024/590 art. 27 i 2024/573 art. 31 każą państwom ustanowić kary i powiadomić o nich Komisję „przed dniem
  1 stycznia 2026 r.”. Ustawę zmieniła później tylko DU/2025/1863 (od 13.01.2026): reguła wydatkowa NFOŚiGW
  w art. 70, bez odesłań do UE.
- Kontekst (nie przeoczenie): uzasadnienie rządowego projektu, z którego powstała DU/2025/1863 (druk
  nr 1855, X kadencja), przywołuje 2024/573 i 2024/590 i zapowiada, że dalsze przepisy „zostaną określone na
  etapie zmiany ustawy z dnia 15 maja 2015 r.”. To znana zaległość we wdrożeniu; rząd ją zapowiedział, ale do
  stanu z 11.12.2026 nie jest zrealizowana. Skala jest największa w D8 i obejmuje przepis karny, stąd
  zestawienie z #5 (prekursory), gdzie wzorzec jest ten sam.
- Źródła: tekst ujednolicony Sejmu DU/2015/881; CELLAR 32024R0590 i 32024R0573 (PL, XHTML), załącznik VIII;
  druk 1855 (api.sejm.gov.pl).

- Ten sam problem w drugiej ustawie (dopisane 11.12.2026): ustawa o zapobieganiu zanieczyszczaniu morza przez statki
  (DU/1995/243, t.j. DU/2024/1786). Definiuje „substancję kontrolowaną” przez art. 3 pkt 4 rozporządzenia 1005/2009
  (art. 4 pkt 4), „fluorowane gazy cieplarniane” przez art. 2 pkt 1 rozporządzenia 517/2014 (art. 4 pkt 7) i wymagania
  dla statków przez „przepisy tego rozporządzenia” 1005/2009 (art. 6 pkt 3). Na tych definicjach stoi art. 36a
  pkt 2, 4, 6, 9 i 11: kara pieniężna dla armatora do 50 000 SDR (m.in. za niezapobieganie emisjom i wyciekom substancji
  kontrolowanych i fluorowanych gazów). Rozporządzenie 2024/590 art. 31 uchyla 1005/2009 z korelacją (art. 18
  stosowano przejściowo do 2.03.2025). Jedyna późniejsza nowelizacja (DU/2024/834, art. 3) zmieniła tylko nazwę działu
  administracji w art. 13f.
- Uzupełnienie (dopisane 11.12.2026, 16:35): ta sama ustawa o substancjach zubożających (art. 2 ust. 4 pkt 2 i art. 45
  ust. 3 pkt 1) obejmuje personel z rozporządzeń wykonawczych 1497/2007 i 1516/2007 (kontrole szczelności systemów
  przeciwpożarowych i urządzeń chłodniczych) i powierza Państwowej Straży Pożarnej kontrolę przestrzegania 1497/2007.
  Rozporządzenie wykonawcze 2026/1444 (Dz. Urz. UE z 3.07.2026, w mocy od 23.07.2026) uchyla oba akty bez następcy
  i bez korelacji: wymogi kontroli szczelności są dziś w samym 2024/573. Ostatnia nowelizacja ustawy (DU/2025/1863,
  art. 5) dodała tylko limit wydatków NFOŚiGW w art. 70.

### D8 #11. Ustawa o udzielaniu cudzoziemcom ochrony na terytorium RP (DU/2003/1176): procedura dublińska, definicje i właściwość Szefa Urzędu opierają się na rozporządzeniu 604/2013 (Dublin III) i 603/2013 (Eurodac), uchylonych przez rozporządzenia paktu o migracji i azylu 2024/1351 i 2024/1358

- W tekście: 44 wzmianki o 604/2013 (17 w art. 75a o przekazaniach, po kilka w art. 8, 36, 37, 61) i 9 o 603/2013;
  ani jednej o 2024/1351 i 2024/1358. Tak samo w tekście jednolitym ogłoszonym 30.06.2026 (DU/2026/862), już po
  dniu rozpoczęcia stosowania paktu. Ostatnia nowelizacja to DU/2026/203 (od 5.03.2026), bez zmian w tym zakresie.
- 2024/1351 art. 83: „Rozporządzenie (UE) nr 604/2013 traci moc ze skutkiem od dnia 1 lipca 2026 r.” (art. 85:
  stosowanie od 1.07.2026, część przepisów od 11.06.2024; CELLAR podaje koniec mocy 604/2013 na 11.06.2026,
  rozbieżności nie wyjaśnialiśmy, w obu wariantach przed dniem badania). Ten sam art. 83 każe czytać odesłania do
  604/2013 jako odesłania do 2024/1351 według tabeli w załączniku II.
- Skutki po przeczytaniu: art. 2 pkt 9b definiuje „państwo członkowskie” jako państwo, „które stosuje
  rozporządzenie […] nr 604/2013”, a takiego państwa już nie ma. Art. 36 ust. 2 pkt 1 czyni Szefa Urzędu organem
  właściwym w sprawach z art. 17, 18, 21–23, 25, 33 i 34 rozporządzenia 604/2013; według tabeli korelacji to
  dziś art. 35, 36, 39–41, 41 i 51, a art. 33 (mechanizm wczesnego ostrzegania) nie ma odpowiednika. Art. 36
  ust. 2 pkt 2 i ust. 3 przypisują mu zadania z art. 13, 18 i 29 rozporządzenia 603/2013. Art. 2 pkt 9d
  („relokacja”) odsyła do rozdziału III rozporządzenia 604/2013.
- Kontekst (nie przeoczenie ustawodawcy w ogóle): ustawa z 15.05.2026 o udziale RP w systemie Eurodac
  (DU/2026/760, od 12.06.2026) wdraża 2024/1358 i powołuje się wprost na 2024/1351 (m.in. „Szef Urzędu do Spraw
  Cudzoziemców wskazuje odpowiedzialne państwo członkowskie” na podstawie art. 37 ust. 1 i art. 68 ust. 3
  2024/1351), ale ustawy o ochronie nie zmienia. Nowelizacja ustawy o cudzoziemcach DU/2025/1794 dopisała przy
  604/2013 publikator „Dz. Urz. UE L 2024/1351”, czyli potraktowała akt uchylający jak zmianę. W Sejmie jest
  poselski projekt zmiany ustawy o ochronie (druk 3039 z 3.08.2026); nie wspomina o 604/2013 ani o pakcie.
- Ta sama para występuje w ustawie o cudzoziemcach (23 wzmianki o 604/2013) i w ustawie o udziale RP
  w SIS/VIS (art. 6 pkt 7). Wątek polityczny (stanowisko rządu wobec paktu) zostawiamy poza oceną: znalezisko
  dotyczy tylko tego, do jakich aktów odsyła tekst.
- Źródła: tekst ujednolicony Sejmu DU/2003/1176 i DU/2026/862; CELLAR 32024R1351 (PL, XHTML), art. 83, 85,
  załącznik II; DU/2026/760; druk 3039 (api.sejm.gov.pl).

### D8 #12. Prawo lotnicze (DU/2002/1112) i ustawa o PAŻP (DU/2006/1829): podstawą służb żeglugi powietrznej, certyfikacji instytucji i kar pieniężnych są rozporządzenia jednolitej przestrzeni powietrznej 549/2004, 550/2004 i 551/2004, uchylone przez 2024/2803, oraz 552/2004, uchylone przez 2018/1139

- W Prawie lotniczym (tekst ujednolicony z 2.11.2026): 549/2004 4 razy, 550/2004 14, 551/2004 2, 552/2004 7.
  2024/2803 pojawia się raz, tylko w przypisie jako akt zmieniający rozporządzenie 2018/1139. W ustawie o PAŻP
  art. 3 ust. 1 pkt 1 lit. a–d wymienia wszystkie cztery uchylone rozporządzenia; 2024/2803 brak.
- 2024/2803 art. 56: „Rozporządzenia (WE) nr 549/2004, (WE) nr 550/2004 i (WE) nr 551/2004 tracą moc, bez
  uszczerbku dla art. 58”, odesłania czyta się według tabeli w załączniku II. Rozporządzenie weszło w życie
  20. dnia po publikacji z 11.11.2024; część przepisów stosuje się od 2.12.2026 (CELLAR podaje koniec mocy 551/2004
  na 1.12.2024, a 549/2004 i 550/2004 na 2.12.2026).
- Przepis o karach: art. 209c ust. 1 („Instytucja zapewniająca służby żeglugi powietrznej działająca z naruszeniem
  obowiązków lub warunków wynikających z przepisów rozporządzenia nr 550/2004/WE lub rozporządzenia nr 552/2004/WE
  podlega karze pieniężnej w wysokości od 20 000 do 40 000 zł”) i załącznik nr 3 (lp. 1.2–1.6: art. 12 ust. 1–3
  i art. 13 ust. 1–2 rozporządzenia 550/2004; lp. 2.1: art. 6 ust. 2 rozporządzenia 552/2004). Według tabeli
  korelacji art. 12 to dziś art. 36, a art. 13 to art. 42 rozporządzenia 2024/2803. Dla 552/2004 tabela nie
  pomaga, bo uchyliło je wcześniej rozporządzenie 2018/1139. Art. 209c ust. 4 karze „uprawniony podmiot, o którym
  mowa w art. 3 ust. 1 rozporządzenia nr 550/2004/WE”, a art. 3–6 tego rozporządzenia nie mają odpowiednika
  („—”) w tabeli.
- Właściwość i wymogi: art. 66b ust. 2 i art. 127 ust. 1 odsyłają do „wspólnych wymogów” określonych na
  podstawie art. 6 rozporządzenia 550/2004, który także nie ma odpowiednika. Art. 127 ust. 4 nazywa Prezesa ULC
  państwową władzą nadzorującą „w rozumieniu art. 4 ust. 1” rozporządzenia 549/2004; tu tabela daje art. 4 ust. 1
  rozporządzenia 2024/2803.
- Kontekst: od 1.12.2024 weszło w życie dziewięć nowelizacji Prawa lotniczego (od DU/2025/31 do DU/2026/864).
  DU/2026/864 przepisała przypis z listą zmian 2018/1139 łącznie z „Dz. Urz. UE L 2024/2803”, ale odesłań do
  549–552/2004 nie zmieniła żadna z nich (sprawdzone w tekstach DU/2025/1668, DU/2026/607, 864 i 1157).
- Źródła: teksty ujednolicone Sejmu DU/2002/1112 i DU/2006/1829; CELLAR 32024R2803 (PL, XHTML), art. 56, 59,
  załącznik II; teksty DU/2026/607, 864 i 1157.

### D8 #13. Ustawa o giełdach towarowych art. 55d, 58a–58d i 59a–59c: przepisy karne i kary pieniężne za wykorzystanie i ujawnienie informacji wewnętrznej oraz manipulację na aukcjach uprawnień do emisji opisują czyn przez art. 37–42 rozporządzenia 1031/2010, które skreślono w 2019 r., a całe rozporządzenie uchylono w 2023 r.

- Art. 58a ust. 1: „Kto wbrew zakazowi, o którym mowa w art. 38 ust. 1 rozporządzenia 1031/2010, wykorzystuje
  informację wewnętrzną, o której mowa w art. 37 lit. a rozporządzenia 1031/2010 […], podlega grzywnie do
  5 000 000 zł albo karze pozbawienia wolności od 3 miesięcy do lat 5”, ust. 2: od 6 miesięcy do lat 8. Tak samo
  art. 58b–58c (art. 39), art. 58d (art. 42 ust. 2, kara KNF do 100 000 zł), art. 59a–59c (manipulacja „o której
  mowa w art. 37 lit. b”), art. 55d (lista osób z art. 42 ust. 1). Definicja w pierwszym z dwóch art. 2 pkt 21 (por. D6 #57).
- Rozporządzenie delegowane 2019/1868 (Dz.U. L 289 z 8.11.2019, w życiu 20. dnia po publikacji) w art. 1 pkt 33:
  „uchyla się art. 37–43”. Uprawnienia do emisji stały się instrumentami finansowymi i nadużycia na aukcjach
  podlegają rozporządzeniu MAR (596/2014). Rozporządzenie 2023/2830 art. 57 uchyliło całe 1031/2010; tabela
  korelacji (załącznik IV) przypisuje art. 37–43 numery 46–52, ale te artykuły 2023/2830 dotyczą powiadamiania
  o praniu pieniędzy i o nadużyciach na rynku przez platformę aukcyjną. Przez tabelę nie da się więc odtworzyć
  znamion „informacji wewnętrznej, o której mowa w art. 37 lit. a”.
- Skala w innych ustawach (bez przepisów karnych, nie czytane jednostka po jednostce): ustawa o obrocie
  instrumentami finansowymi 41 wzmianek o 1031/2010 (m.in. art. 3 pkt 4c, 29a, 29b), ustawa o nadzorze nad rynkiem
  kapitałowym 8, ustawa o nadzorze nad rynkiem finansowym 1, ustawa o systemie zarządzania emisjami (KOBiZE) 1;
  wszędzie 0 wzmianek o 2023/2830. Ustawa o handlu uprawnieniami (DU/2015/1223) już odsyła do 2023/2830 (6 razy),
  więc nowe rozporządzenie było ustawodawcy znane.
- Od 21.12.2023 weszły w życie trzy nowelizacje ustawy o giełdach towarowych (DU/2024/1881, DU/2025/820, DU/2026/516), bez zmian
  w tym zakresie.
- Źródła: tekst ujednolicony Sejmu DU/2000/1099; CELLAR 32019R1868 i 32023R2830 (PL, XHTML), załącznik IV.

### D8 #14. Ustawa o rejestracji i ochronie nazw pochodzenia, oznaczeń geograficznych oraz gwarantowanych tradycyjnych specjalności (DU/2023/588): krajowa procedura dla żywności, win i napojów spirytusowych odsyła do rozporządzenia 1151/2012 (uchylonego) i do skreślonych przepisów rozporządzenia 2019/787

- W tekście: 42 wzmianki o 1151/2012, 43 o 1308/2013, 37 o 2019/787, ani jednej o 2024/1143. Ustawa nie była
  nowelizowana od uchwalenia (ELI: brak aktów zmieniających).
- 2024/1143 (stosowane od 13.05.2024) w art. 94: „Rozporządzenie (UE) nr 1151/2012 traci moc”, a w art. 84 i 85
  zmienia 1308/2013 i 2019/787, przenosząc do siebie procedury rejestracji oznaczeń win i napojów spirytusowych.
  Art. 85 m.in. „w art. 3 skreśla się pkt 6 i 7”, „skreśla się art. 16 i 21”, „skreśla się art. 24–33”,
  „skreśla się art. 35, 36, 38, 39 i 40” rozporządzenia 2019/787.
- Ustawa odsyła do art. 2, 16, 21, 22, 23, 24, 25, 27, 31, 32 i 38 rozporządzenia 2019/787, w tym w definicji:
  art. 2 pkt 2 lit. c „grupa […] w rozumieniu art. 3 pkt 6 rozporządzenia 2019/787 – w przypadku napojów
  spirytusowych”, a ten punkt skreślono. Odesłania do 1151/2012 da się odczytać przez tabelę korelacji
  (art. 95 i załącznik IV 2024/1143, np. art. 49 → art. 9–10, art. 51 → 17, art. 53 → 24); przepisów karnych
  opartych na tych odesłaniach w ustawie nie ma.
- Ta sama para 1151/2012 występuje operatywnie w ustawie o jakości handlowej artykułów rolno-spożywczych
  (art. 17 ust. 1 pkt 1 lit. h; ta ustawa wymienia już raz 2024/1143), w Prawie własności przemysłowej (art. 174
  ust. 3) i w ustawie o Inspekcji Weterynaryjnej (art. 32 ust. 5).
- Źródła: tekst DU/2023/588 (Dziennik Ustaw, brak tekstu ujednoliconego, bo brak zmian); CELLAR 32024R1143
  (PL, XHTML), art. 84, 85, 94, 95, załącznik IV.

### D8 #15. Ustawa o drogach publicznych art. 4 pkt 26 i art. 5 ust. 2a, ustawa o elektromobilności art. 2 pkt 23, specustawa o strategicznych inwestycjach (DU/2015/1265) art. 2a pkt 3: zasięg „transeuropejskiej sieci drogowej” i „sieci bazowej TEN-T” wyznacza rozporządzenie 1315/2013, uchylone od 18.07.2024 przez 2024/1679

- Drogi publiczne, art. 4 pkt 26: „transeuropejska sieć drogowa – sieć drogową na terytorium Rzeczypospolitej
  Polskiej określoną w załączniku I do rozporządzenia […] nr 1315/2013”. Od tej definicji zależy zakres rozdziału 2a
  (tunele w sieci TEN-T) i art. 24ga (zarządzanie bezpieczeństwem infrastruktury drogowej). Art. 5 ust. 2a
  (zaliczanie dróg dojazdowych do portów do dróg krajowych) odsyła do załącznika II.
- 2024/1679 art. 68: „Rozporządzenie (UE) nr 1315/2013 traci moc ze skutkiem od dnia 18 lipca 2024 r.”, odesłania
  czyta się według tabeli w załączniku VII. Nowe rozporządzenie ma nowe mapy i trzy poziomy sieci (bazowa,
  bazowa rozszerzona, kompleksowa), więc odczyt przez tabelę zmienia treść definicji, a nie tylko numer.
- W żadnej z trzech ustaw nie ma wzmianki o 2024/1679. Słabsze niż #10–#14: brak przepisów karnych, definicje
  da się czytać dynamicznie przez klauzulę z art. 68.
- Źródła: teksty ujednolicone Sejmu DU/1985/60, DU/2018/317, DU/2015/1265; CELLAR 32024R1679 (PL, XHTML), art. 68.

### D8 #16. Prawo farmaceutyczne: obok trybu z rozporządzenia 2019/6 („weterynaryjny produkt leczniczy”) obowiązuje dawny krajowy tryb dopuszczania „produktu leczniczego weterynaryjnego” oparty na dyrektywie 2001/82, uchylonej od 28.01.2022

- W tekście jednolitym (DU/2001/1381, stan z 27.11.2026) „produkt leczniczy weterynaryjny” pada ok. 257 razy,
  „weterynaryjny produkt leczniczy” (termin rozporządzenia 2019/6) ok. 24 razy; dyrektywa 2001/82 11 razy,
  rozporządzenie 2019/6 15 razy.
- Nowy tryb dopisywano punktowo: odnośnik do tytułu, opłaty w art. 36 ust. 1a, badania kliniczne w art. 37a.
- Dawny tryb stoi bez zmian: art. 10 ust. 2a–2b, art. 15a, 16a, art. 21 ust. 2a (odesłanie do załącznika I
  dyrektywy 2001/82), art. 23b ust. 1, definicja w art. 2 pkt 3e. Nie znaleźliśmy przepisu, który wyłączałby te
  jednostki albo mówił, że stosuje się je tylko do spraw wszczętych przed 28.01.2022. Osobnej ustawy o produktach
  leczniczych weterynaryjnych nie ma (wyszukiwanie w API ELI, 11.12.2026).
- Rozporządzenie 2019/6 stosuje się bezpośrednio od 28.01.2022, a jego art. 149 uchylił dyrektywę 2001/82. Krajowe
  przepisy o dopuszczaniu są więc wypierane pierwszeństwem prawa UE, ale formalnie obowiązują i opisują procedurę,
  której podstawa unijna nie istnieje. Skutków praktycznych (czy URPL coś na ich podstawie wydaje) nie badaliśmy.
  Datę i artykuł uchylający podajemy z wiedzy o rozporządzeniu, bez sprawdzenia w CELLAR.

- Ten sam dawny tryb: art. 15a ust. 5 (wydłużenie okresu ochrony danych dla produktów weterynaryjnych dla ryb,
  pszczół itd.) odsyła do „procedury, o której mowa w art. 5 decyzji Rady nr 1999/468/WE”. Decyzję tę uchyliło
  rozporządzenie 182/2011 od 1.03.2011.

### D8 #17. Ustawa o wymaganiach weterynaryjnych przy przemieszczaniu w celach niehandlowych zwierząt domowych (DU/2004/625): cały rozdział o podróżach ze zwierzętami, z przepisem karnym, stoi na rozporządzeniu 576/2013, które przestało się stosować 21.04.2026, a nowelizacja z listopada 2025 r. dopisała do niego nowe odesłania

- Rozporządzenie 576/2013 uchylił art. 270 ust. 2 rozporządzenia 2016/429 („prawo o zdrowiu zwierząt”), a art. 277
  utrzymał jego stosowanie do przemieszczania zwierząt domowych „do dnia 21 kwietnia 2026 r.”. Od 22.04.2026 stosuje
  się część VI rozporządzenia 2016/429 i rozporządzenie delegowane Komisji (UE) 2026/131 z 20.01.2026 (sprawdzone
  w CELLAR, 11.12.2026).
- W ustawie 576/2013 pada 38 razy; 2026/131 ani razu. Na nim stoją art. 24a (kontrola przez powiatowego lekarza
  weterynarii), 24aa, 24b (kontrola celna w punktach wjazdu podróżnych, decyzje o środkach), 24ba i 24bb (zezwolenia
  GLW), 24d i 24e (rejestr lekarzy uprawnionych, paszporty), 24f (oznakowanie), 24h, a także przepis karny art. 85
  ust. 1a pkt 2: grzywna dla tego, kto „dokonuje przemieszczenia … bez spełnienia warunków określonych w art. 6 lub
  art. 10 rozporządzenia nr 576/2013”.
- Ustawa ma nowy tytuł i nowy kształt od ustawy o zdrowiu zwierząt z 21.11.2025 (DU/2025/1795, art. 114, w mocy od
  18.03.2026). Ta sama nowelizacja dopisała w art. 24d ust. 1 i 2 szczepienie przeciw wściekliźnie „zgodnie z ust. 2
  lit. a załącznika III do rozporządzenia nr 576/2013”. Uchwalono ją dwa miesiące przed przyjęciem 2026/131
  przez Komisję, ale termin 21.04.2026 był w art. 277 rozporządzenia 2016/429 od 2016 r.; weszła w życie 34 dni
  przed końcem stosowania 576/2013. Po DU/2025/1795 ustawy nie zmieniano (API ELI,
  11.12.2026).
- Art. 270 ust. 2 rozporządzenia 2016/429 każe czytać odesłania według tabeli korelacji z załącznika V. Ta tabela
  przenosi m.in. art. 6 na art. 247 i 252, art. 10 na art. 249 i 252, a art. 36, 37 i 42 na art. 257–262, 256 i 268.
  Nie ma natomiast odpowiedników („—”) dla art. 34 i 35 (kontrole w punktach wjazdu podróżnych i środki: odesłanie,
  izolacja, uśmiercenie), na których stoją kompetencje organów celnych i lekarzy weterynarii w art. 24b ust. 1, 4a,
  5a i 6. Nie ma też wierszy dla załączników, więc brak odpowiednika dla załącznika III (szczepienie przeciw
  wściekliźnie) dopisanego w 2025 r. W przepisie karnym korelacja prowadzi do artykułów, które same odsyłają do aktów
  delegowanych; czy taki opis czynu spełnia wymóg określoności, oceni prawnik.
- Nie sprawdzaliśmy, czy w Sejmie lub w rządzie leży projekt dostosowania tej ustawy.

- Druga ustawa (dopisane 11.12.2026): ustawa o Inspekcji Weterynaryjnej art. 31 ust. 1 pkt 9 przewiduje opłatę
  za „wydanie decyzji, o której mowa w art. 35 ust. 1 rozporządzenia … nr 576/2013”. Art. 35 to ten przepis, który
  w tabeli korelacji 2016/429 nie ma odpowiednika. Ustawa o zdrowiu zwierząt (DU/2025/1795) zmieniała ustawę
  o Inspekcji Weterynaryjnej, ale art. 31 nie ruszyła.

### D8 #18. (drobne) Ustawa o ARiMR art. 5 ust. 2: pomoc na przygotowanie wniosku o rejestrację oznaczenia geograficznego dla grup „będących małymi lub średnimi przedsiębiorstwami w rozumieniu art. 2 lit. b rozporządzenia Komisji (WE) nr 70/2001”

Rozporządzenie 70/2001 stosowało się do 30.06.2008 (data końca mocy z CELLAR, lista robocza). Ustęp przepisał art. 66
ustawy o oznaczeniach geograficznych (DU/2023/588): zamieniono w nim podmiot (zamiast „wnioskodawcy” z ustawy z 2004 r.
„grupy w rozumieniu art. 2 pkt 2” nowej ustawy), a odesłanie do 70/2001 zostało. Tak jest też w tekście jednolitym
DU/2026/942. Definicja MŚP z 70/2001 (po zmianie 364/2004) jest w treści bliska obecnej z załącznika I do 651/2014
i 2022/2472, więc skutek praktyczny jest mały. „Grupa” z art. 2 pkt 2 ustawy z 2023 r. sama odsyła do skreślonych
przepisów rozporządzenia 2019/787 (D8 #14).

### D8 #19. Ustawy o ochronie granicy państwowej i o Straży Granicznej: udział w działaniach Frontexu opisany przez rozporządzenia 2007/2004 i 863/2007, uchylone w 2016 r., i nazwę agencji sprzed 2016 r.

- Ustawa o ochronie granicy (t.j. DU/2026/919) art. 17c–17e: minister może wystąpić do „Europejskiej Agencji
  Zarządzania Współpracą Operacyjną na Zewnętrznych Granicach…” o oddelegowanie zespołów „w przypadkach określonych
  w rozporządzeniu nr 863/2007”; funkcjonariusze zagraniczni działają „w zakresie określonym” w 863/2007 albo
  2007/2004. Ustawa o Straży Granicznej: rozdział 14b (art. 147o–147p: krajowa rezerwa ekspertów, delegowanie „na
  zasadach określonych odpowiednio w rozporządzeniu nr 863/2007 albo rozporządzeniu nr 2007/2004”, udostępnianie sprzętu)
  i przepis o dietach w działaniach „Agencji Frontex” zgodnie z 2007/2004. W korpusie nie ma ani jednego odesłania do
  2016/1624 ani do 2019/1896.
- Art. 82 rozporządzenia 2016/1624 uchylił 2007/2004 i 863/2007, ale korelację (zał. II) przewidział tylko dla
  2007/2004. Dla 863/2007, na którym stoją szybkie interwencje i art. 17c, takiej klauzuli nie ma. Rozporządzenie
  2016/1624 uchylił z kolei art. 123 rozporządzenia 2019/1896 (z korelacją, zał. VI). Agencja od 2016 r. nazywa się
  Europejską Agencją Straży Granicznej i Przybrzeżnej. W 2019/1896 jest nowy model (stała służba, rozmieszczenia
  od 2021 r., art. 54–58), którego ustawy nie opisują. Sprawdzone w CELLAR 11.12.2026.
- Mechanizmy (szybkie interwencje, wspólne operacje, sprzęt) istnieją dalej, więc przepisy da się stosować przez
  łańcuch korelacji, z wyjątkiem odesłań do 863/2007. Dwa uchylenia wstecz, w ustawach zmienianych wielokrotnie
  w latach 2021–2026.

- Ustawa o ochronie granicy art. 17g: Komendant Główny SG jest Krajowym Ośrodkiem Koordynacji do Spraw Eurosur
  „na zasadach określonych w rozporządzeniu … nr 1052/2013”. EUROSUR przeniesiono do rozporządzenia 2019/1896
  (art. 123 ust. 1: 1052/2013 traci moc, z korelacją, zał. VI).

### D8 #20. Prawo energetyczne: 29 odesłań do rozporządzenia gazowego 715/2009, uchylonego od 5.02.2025, w tym kara pieniężna, certyfikacja operatora systemu magazynowania i kompetencje Prezesa URE; nowelizacja wodorowa z tego samego okresu wprowadziła już 2024/1789 w sąsiednich punktach

- Tekst ujednolicony Kancelarii Sejmu (stan na 1.12.2026): 715/2009 występuje 29 razy, 2024/1789 8 razy.
- Na 715/2009 stoją:
  - art. 9c ust. 1 pkt 5 i 12 (obowiązki OSP gazowego, w tym ENTSO gazu „o którym mowa w art. 4” 715/2009);
  - art. 9g ust. 12 (obowiązek stosowania metod i zasad przyjętych na podstawie 715/2009);
  - art. 9h ust. 7 pkt 6–7 i ust. 8 pkt 8 (wyznaczanie operatora);
  - art. 9h3 (certyfikacja operatora systemu magazynowania „zgodnie z procedurą określoną w art. 3a rozporządzenia
    715/2009”, opinia Komisji z art. 3a ust. 6, kontrola kryteriów);
  - art. 23 ust. 2 pkt 11a, 11b, 14b, 14d (kompetencje Prezesa URE, m.in. kontrola obowiązków z 715/2009 i aktów
    wydanych na podstawie jego art. 6, 8 i 23);
  - art. 56 ust. 1 pkt 1e: kara pieniężna dla tego, kto „nie przestrzega obowiązków wynikających z przepisów
    rozporządzenia … nr 715/2009”, i pkt 19;
  - art. 56 ust. 8.
  (Odesłania w art. 15ab i 16 to tylko tytuły rozporządzeń 2018/1999 i 2022/869, które zmieniały 715/2009.)
- Rozporządzenie 2024/1789 (art. 88 uchylenie z korelacją, zał. III; art. 89: stosuje się od 5.02.2025) przenosi
  m.in. art. 3 na art. 14, art. 3a na art. 15 (certyfikacja operatorów magazynowania) i art. 4 na art. 24 (ENTSO
  gazu). Kluczowe przepisy mają więc odpowiedniki, ale pod innymi numerami. Część przepisów 715/2009 nie ma odpowiednika
  („—” m.in. przy art. 6 ust. 6–7 i art. 8 ust. 6–7). Sprawdzone w CELLAR 11.12.2026.
- Nowelizacja DU/2024/1881 (w mocy od 20.01.2025, 16 dni przed uchyleniem 715/2009) wprowadziła definicję
  „rozporządzenia 2024/1789” i dodała w art. 23 ust. 2 pkt 11i (specjalna opłata z art. 5 ust. 4 rozporządzenia
  2024/1789). Pozostawiła przy tym pkt 11a, 11b, 14b i 14d tego samego ustępu oraz przepis karny na 715/2009.
- Przy przepisie karnym korelacja wymaga przełożenia odesłania do całego uchylonego aktu na nowy, szerszy akt
  (gaz odnawialny, wodór). Czy kara „za nieprzestrzeganie 715/2009” obejmuje obowiązki z 2024/1789, oceni prawnik.

### D8 #21. Ustawa o bezpieczeństwie żywności i żywienia: cały dział V „Urzędowe kontrole żywności”, z karą pieniężną w art. 103, opisany przez rozporządzenie 882/2004, uchylone od 14.12.2019

- Tekst jednolity DU/2026/1399: 882/2004 występuje 26 razy, rozporządzenie 2017/625 ani razu. Tymczasem ustawy
  o Inspekcji Weterynaryjnej (94×), o paszach (28×), o produktach pochodzenia zwierzęcego (25×), o ochronie roślin
  i o PIORiN odsyłają już do 2017/625.
- Na 882/2004 stoją:
  - art. 1 ust. 2 pkt 3 i 4 (zakres ustawy: właściwość organów kontroli „na zasadach określonych” w 882/2004
    i wymagania kontroli „w zakresie nieuregulowanym” w 882/2004);
  - art. 3 pkt 13 („monitoring”);
  - art. 61, 62, 65, 66 (zatwierdzanie zakładów, cofanie i zawieszanie zatwierdzenia „w przypadkach określonych
    w art. 31 ust. 2 lit. e”);
  - art. 73 ust. 1 (organy urzędowej kontroli „o których mowa w art. 4”);
  - art. 75 (opłaty wg art. 27–29), art. 77 (rygor natychmiastowej wykonalności decyzji z art. 54), art. 78
    (laboratoria referencyjne z art. 33);
  - art. 79–82 (graniczne kontrole sanitarne „na zasadach określonych w art. 15–24”, działania z art. 18–21);
  - art. 88 (plan awaryjny z art. 13), art. 94 (plan wieloletni z art. 41–42);
  - art. 103 ust. 1 pkt 6: kara pieniężna (do trzydziestokrotności przeciętnego wynagrodzenia) za działalność
    wbrew decyzji o zamknięciu zakładu „na podstawie art. 54 ust. 2 lit. e rozporządzenia nr 882/2004”.
- Rozporządzenie 2017/625 art. 146: 882/2004 i 854/2004 tracą moc od 14.12.2019, a odesłania czyta się wg tabel
  korelacji w zał. V (CELLAR, 11.12.2026). Odpowiedniki są pod innymi numerami: kontrole na granicy (art. 15–24) to
  dziś art. 44–76 i system punktów kontroli granicznej, opłaty (art. 27–29) to art. 79–84, laboratoria (art. 33)
  to art. 100, plany (art. 41–42) to art. 109–111, zatwierdzanie zakładów ma własny art. 148. Część ustępów
  (np. art. 27 ust. 3 i 5–7) nie ma odpowiednika.
- Od 14.12.2019 ustawę zmieniano dziewięć razy (od DU/2020/284 do DU/2026/1123) i dział V został bez zmian.
- W tej samej ustawie art. 16 pkt 2 i art. 17 ust. 1 (najwyższe poziomy zanieczyszczeń, krajowe poziomy „inne niż
  określone w rozporządzeniu nr 1881/2006”) odsyłają do 1881/2006. Uchyliło je rozporządzenie 2023/915 (art. 9,
  z korelacją, zał. II).
- Dwa dalsze odesłania w tej ustawie (dopisane 11.12.2026, 16:52), oba z korelacją albo klauzulą odczytu, więc
  słabsze, ale pokazują ten sam wzorzec:
  - art. 3 ust. 3 pkt 60 lit. a: „żywność tradycyjna”, czyli produkty o nazwach zarejestrowanych według 509/2006
    i 510/2006 (uchylonych od 3.01.2013 przez 1151/2012 art. 58, z tabelą korelacji; dziś 2024/1143). Na tej
    definicji stoją odstępstwa higieniczne z art. 69. Ustawa o rejestracji nazw (DU/2023/588, art. 64) poprawiła
    w 2023 r. tylko lit. b (nowa ustawa krajowa), a lit. a z aktami uchylonymi 10 lat wcześniej zostawiła.
  - art. 73 ust. 1 pkt 1 lit. c: podział kompetencji przy przywozie produktów złożonych („w zakresie nieobjętym
    decyzją 2007/275”). Decyzję uchyliło rozporządzenie wykonawcze 2021/632 od 21.04.2021 (art. 4, ogólna klauzula
    odczytu, bez tabeli).
  - art. 50 ust. 4 (dopisane 11.12.2026, 18:50): żywność ekologiczną „określoną przepisami” 834/2007, 889/2008
    i 1235/2008 „można znakować dodatkowo” według tych rozporządzeń. 834/2007 zastąpiło 2018/848 od 1.01.2022
    (art. 56, z tabelą korelacji); 889/2008 i 1235/2008 uchylano etapami (CELLAR: do 31.12.2027). Ustawa nie
    powołuje 2018/848 ani razu. Przepis fakultatywny, słabszy.

### D8 #22. (świeże) Ustawa o jakości handlowej artykułów rolno-spożywczych art. 40 ust. 4 pkt 1: wykroczenie rzeźni opisane przez art. 12, 16 i 20 rozporządzenia 543/2008 (normy dla mięsa drobiowego), uchylonego od 9.03.2026; lipcowa nowelizacja ustawy tego nie zmieniła

- Art. 40 ust. 4 pkt 1 lit. a i b: grzywna dla tego, kto „prowadząc rzeźnię” nie prowadzi dokumentacji „zgodnie
  z przepisami art. 12 ust. 1 rozporządzenia … nr 543/2008” albo kontroli wody wchłoniętej wg „art. 16 ust. 1–3
  i art. 20 ust. 3 rozporządzenia nr 543/2008”. 543/2008 jest też w odnośniku 1 (lit. n). Łącznie 10 wzmianek,
  0 wzmianek o następcach.
- Rozporządzenie delegowane 2026/343 (Dz.U. L z 17.02.2026, w mocy od 9.03.2026, CELLAR) art. 17: 543/2008 traci
  moc, odesłania czyta się „w stosownych przypadkach” jako odesłania do 2026/343 i rozporządzenia wykonawczego
  2026/344 wg tabeli w zał. XII. Według tabeli art. 12 przechodzi do art. 11 (2026/343) i art. 4 (2026/344),
  art. 16 do art. 14 ust. 4 i art. 6, art. 20 do art. 14 i art. 8. Opis czynu trzeba więc składać z dwóch nowych
  aktów.
- Ustawa z 17.07.2026 o zmianie ustawy o jakości handlowej (DU/2026/1154, w mocy od 16.09.2026) uchwalona cztery
  miesiące później przebudowała odnośnik 1 (uchyliła lit. a, p, x, z i dodała lit. zx–zzd, m.in. normy dla oliwy,
  owoców i warzyw). 2026/343 i 2026/344 nie dodała, lit. n z 543/2008 i art. 40 ust. 4 zostawiła bez zmian.

- Ustawa o ochronie zwierząt (t.j. DU/2026/1485) art. 12j pkt 5: przepisów o kurczętach brojlerach nie stosuje się
  do kurcząt z „systemu ekstensywnego chowu ściółkowego z dostępem do wolnego wybiegu, o których mowa
  w rozporządzeniu Komisji (WE) nr 543/2008 … w załączniku V, w lit. b–e”. Tekst jednolity ogłoszony już po
  9.03.2026 zachowuje odesłanie. W tym samym przepisie tytuł 543/2008 podaje „rozporządzenie Rady (WE) nr 1243/2007”
  zamiast 1234/2007 (błąd w numerze aktu, niezależny od D8).

### D8 #23. (świeże) Prawo energetyczne art. 56 ust. 1 pkt 40 i 41 oraz art. 3 pkt 11j: kary pieniężne za raportowanie REMIT i definicja „rynku zorganizowanego” na rozporządzeniu wykonawczym 1348/2014, uchylonym od 29.04.2026

- Art. 56 ust. 1 pkt 40: kara dla tego, kto nie przekazuje Agencji danych z art. 8 ust. 1 rozporządzenia 1227/2011
  „w terminach, o których mowa w przepisach rozporządzenia 1348/2014”. Pkt 41: kara za nieprzekazanie informacji
  „w terminie, o którym mowa w art. 8 i art. 9 rozporządzenia 1348/2014”. Art. 3 pkt 11j (definicja odpowiedzi
  odbioru) posługuje się „rynkiem zorganizowanym w rozumieniu art. 2 pkt 4” 1348/2014. Tekst ujednolicony ze stanem
  na 1.12.2026, 4 wzmianki, następca ani razu.
- Rozporządzenie wykonawcze 2026/256 (Dz.U. L z 9.04.2026, CELLAR) art. 16: 1348/2014 traci moc od 29.04.2026.
  Przejściowo, do 29.10.2027, obowiązują tylko art. 3, art. 11 ust. 1 i załącznik. Odesłania „traktuje się jako
  odesłania do niniejszego rozporządzenia”, ale bez tabeli korelacji. W 2026/256 art. 8 to „Kanały sprawozdawcze
  w odniesieniu do transakcji”, a art. 9 „Transakcje realizowane za pośrednictwem systemów kojarzenia zleceń”,
  więc odesłanie przepisu karnego do terminów „z art. 8 i art. 9”, czytane wprost, trafia w przepisy o czym innym.
  W art. 2 nowego rozporządzenia nie ma definicji rynku zorganizowanego.
- Kara z art. 56 ust. 1 pkt 40–41 jest wymierzana przez Prezesa URE. Od kwietnia 2026 r. termin, którego
  niedotrzymanie jest karane, trzeba ustalać przez akt, którego ustawa nie wymienia.

### D8 #24. Prawo lotnicze art. 128a–128c i art. 209l pkt 3: nadzór nad służbami żeglugi powietrznej i kara pieniężna na rozporządzeniach wykonawczych 1034/2011 i 1035/2011, uchylonych od 2.01.2020 bez klauzuli o odesłaniach

- Tekst ujednolicony Kancelarii Sejmu (stan na 2.11.2026):
  - art. 128a ust. 1: sprawozdanie roczne „o którym mowa w pkt 9 załącznika I” do 1035/2011;
  - art. 128b: informowanie o zmianach w systemach funkcjonalnych „o których mowa w” 1034/2011, zatwierdzenia
    Prezesa ULC z art. 9 ust. 1 i 2 oraz art. 10 ust. 3 1034/2011 i delegacja do rozporządzenia;
  - art. 128c: wytyczne w zakresie bezpieczeństwa „o których mowa w art. 13” 1034/2011;
  - art. 209l pkt 3: kara pieniężna do 0,5 % obrotu (najwyżej 50 000 zł) dla instytucji zapewniającej służby
    żeglugi powietrznej „za naruszenie obowiązków, o których mowa w pkt 9 załącznika nr 1 do rozporządzenia nr
    1035/2011/UE”.
- Rozporządzenie wykonawcze 2017/373 art. 9 ust. 1: 482/2008, 1034/2011 i 1035/2011 „tracą moc”; stosuje się
  od 2.01.2020 (art. 10). W odróżnieniu od większości przypadków w tym rejestrze nie ma ani tabeli korelacji, ani
  klauzuli „odesłania do uchylonych rozporządzeń traktuje się jako odesłania do niniejszego”. Jest tylko art. 8
  o uznaniu dawnych certyfikatów (CELLAR, 11.12.2026). Wymogi przeniesiono do załączników II–XIII 2017/373
  (Part-ATM/ANS.OR i .AR) w nowym układzie.
- Kara z art. 209l pkt 3 odwołuje się więc do obowiązku z aktu, który od prawie siedmiu lat nie istnieje i dla
  którego prawo UE nie wskazuje następcy. To ta sama ustawa co w #12, a od 1.12.2024 zmieniano ją dziewięć razy.

- Ustawa o PAŻP (t.j. DU/2025/1267) odsyła do rozporządzenia 2096/2005 (wspólne wymogi dla służb żeglugi
  powietrznej) w trzech miejscach:
  - art. 2 ust. 2: Agencja ma prawa i obowiązki instytucji zapewniającej służby określone m.in. w 2096/2005;
  - art. 3 ust. 1 pkt 1 lit. e: Agencja działa zgodnie z 2096/2005;
  - art. 5 ust. 2: plany działalności, pięcioletni i roczny z planem finansowym, „opracowywanymi zgodnie
    z rozporządzeniem Komisji (WE) nr 2096/2005”.
  2096/2005 uchyliło 1035/2011 (od 2011 r., wg listy roboczej), a 1035/2011 uchyliło 2017/373 bez klauzuli
  o odesłaniach. To dwa poziomy uchyleń wstecz. W ustawie nie ma ani 1035/2011, ani 2017/373.

### D8 #25. (świeże) Platforma ODR zlikwidowana 20.07.2025, a trzy ustawy konsumenckie nadal każą do niej kierować: punkt kontaktowy UOKiK ma „zapewnić łącze internetowe do platformy ODR”, umowa o imprezę turystyczną ma o niej informować

- Rozporządzenie 2024/3228 (CELLAR): art. 1 uchyla 524/2013 „ze skutkiem od dnia 20 lipca 2025 r.”, art. 2 ust. 1
  stanowi, że platforma ODR „zostaje zlikwidowana”, a skargi przyjmowano do 20.03.2025. Nie ma następcy ani tabeli
  korelacji, bo nie ma czego przenosić.
- Ustawa o ochronie konkurencji i konsumentów (t.j. DU/2025/1714) art. 32a ust. 2: punkt kontaktowy przy Prezesie
  UOKiK realizuje „zadania określone w rozporządzeniu … nr 524/2013” (pkt 2) i zapewnia „łącze internetowe do
  platformy ODR” (pkt 3). Nowelizacje DU/2025/794 i DU/2026/1296 tego przepisu nie zmieniły.
- Ustawa o pozasądowym rozwiązywaniu sporów konsumenckich (DU/2016/1823, według API ELI nigdy niezmieniana) art. 8:
  podmiot uprawniony rozpatruje spory, „w tym spory objęte rozporządzeniem … nr 524/2013”.
- Ustawa o imprezach turystycznych (t.j. DU/2026/925) art. 42 ust. 4 pkt 5: umowa ma zawierać informację „na temat
  platformy internetowego systemu rozstrzygania sporów zgodnie z rozporządzeniem … nr 524/2013”. Po likwidacji
  platformy ustawę zmieniano dwa razy (DU/2025/1806, DU/2026/1006), za każdym razem bez tego punktu. Zastrzeżenie:
  ten obowiązek przepisuje art. 7 ust. 2 lit. g dyrektywy 2015/2302, a 2024/3228 dyrektywy nie zmieniło. Niespójność
  jest więc najpierw unijna, ale ustawa nakłada obowiązek informowania o czymś, co nie istnieje.

### D8 #26. Ustawa o przeciwdziałaniu praniu pieniędzy: kary administracyjne z art. 148 i wyłączenie z art. 4 na rozporządzeniu 2015/847, zastąpionym od 30.12.2024 przez 2023/1113, które objęło też transfery kryptoaktywów

- Tekst jednolity DU/2025/644 ze zmianami do DU/2026/875: 2015/847 występuje 11 razy, 2023/1113 ani razu. Na 2015/847
  stoją:
  - art. 2 ust. 2 pkt 19 i 23 (definicje: skrót i „transfer środków pieniężnych w rozumieniu rozporządzenia
    2015/847”);
  - art. 4 (wyłączenie krajowych transferów między dostawcami usług płatniczych);
  - art. 148 pkt 1–6: kara administracyjna dla instytucji obowiązanej za niedopełnienie obowiązków „o których mowa”
    w art. 4–6, 7, 8, 10, 11, 12, 14 i 16 rozporządzenia 2015/847.
- Rozporządzenie 2023/1113 art. 39: 2015/847 traci moc z dniem rozpoczęcia stosowania (30.12.2024, art. 40),
  odesłania wg tabeli korelacji w zał. II (CELLAR). Art. 4–13 mają te same numery. Art. 14 przechodzi na art. 24,
  art. 16 na art. 26, więc art. 148 pkt 5 i 6, czytane wprost, trafiają w inne przepisy. Nowe art. 14–23 (obowiązki
  dostawców usług w zakresie kryptoaktywów przy transferach) nie mają odpowiednika w starym akcie. Katalog kar
  w art. 148 ich nie obejmuje, a w korpusie ustaw nie znaleźliśmy innego przepisu, który by je sankcjonował.
  To wymaga sprawdzenia przez prawnika, bo sankcje mogą wynikać z przepisów spoza naszego korpusu.
- Po 30.12.2024 ustawę zmieniano pięć razy (DU/2025/146, 172, 1669, DU/2026/875, 1206), w żadnej z tych nowelizacji
  nie pada 2015/847 ani 2023/1113. Ustawodawca zna 2023/1113: ustawa o wymianie informacji podatkowych
  (t.j. DU/2025/1379, przepisy DAC8) powołuje jej art. 3 pkt 18.

### D8 #27. Ustawa o elektromobilności i paliwach alternatywnych: klasy autobusów w art. 68a i 68e według art. 3 pkt 2 i 3 rozporządzenia 661/2009, które od 6.07.2022 nie obowiązuje, a klauzula odczytu prowadzi do innych definicji

- Ustawa (t.j. DU/2026/1243), art. 68a ust. 1 pkt 3: minimalny udział autobusów na paliwa alternatywne
  w zamówieniach publicznych (32 % do końca 2025 r., potem 46 %) liczy się dla autobusów M3 „klasy I i klasy A,
  o których mowa w art. 3 pkt 2 i 3 rozporządzenia (WE) nr 661/2009”. Art. 68e pkt 2 tymi samymi słowami wyłącza
  z art. 68a pozostałe autobusy M3. Oba przepisy wpisała DU/2021/2269 (w mocy od 24.12.2021), kiedy rozporządzenie
  2019/2144 było już od dwóch lat w Dzienniku Urzędowym, z datą uchylenia 661/2009 na 6.07.2022.
- 661/2009 art. 3 pkt 2 i 3 definiował „pojazd M2 lub M3 klasy I” (ponad 22 pasażerów, miejsca stojące) i „klasy A”
  (do 22 pasażerów). 2019/2144 art. 18 ust. 1 uchyla 661/2009, a ust. 2 każe odczytywać odniesienia do niego jako
  odniesienia do 2019/2144, ale bez tabeli korelacji. Art. 3 pkt 2 i 3 rozporządzenia 2019/2144 to definicje
  systemu monitorowania ciśnienia w oponach i inteligentnego asystenta prędkości. Klasy autobusów 2019/2144 wskazuje
  już tylko przez regulamin EKG ONZ nr 107 (pkt 2.1), w przypisach do załącznika II.
- Odesłanie czytane wprost nie prowadzi więc do żadnej definicji klas. Sens przepisu da się odtworzyć z historii,
  ale zakres obowiązku zamawiającego (które autobusy liczą się do udziału) wisi na uchylonym przepisie.
- Sankcji nie ma: art. 68a to obowiązek zamawiających, który minister monitoruje i ocenia (art. 68d). Po 6.07.2022
  ustawę zmieniano osiem razy (DU/2022/2687, DU/2023/1394, 1506, 1681, DU/2024/834, 1006, 1853, 1881). W żadnej
  z tych nowelizacji nie pada 661/2009 ani 2019/2144; jedyną, która wpisała to odesłanie, jest DU/2021/2269.

### D8 #28. Ustawa o wykonywaniu działalności gospodarczej w zakresie wytwarzania i obrotu bronią: oznakowanie broni (z sankcją karną z art. 135), rejestry i zezwolenia wskazują państwa „zgodnie z rozporządzeniem 1106/2012”, uchylonym od 1.01.2021 bez klauzuli odczytu

- Ustawa (DU/2019/1214, t.j. DU/2023/1743, później zmieniana) powołuje nomenklaturę państw z rozporządzenia
  Komisji 1106/2012 osiem razy:
  - art. 44 ust. 2 pkt 2: oznakowanie strzeleckiej broni palnej obejmuje „państwo lub miejsce wytworzenia, zgodnie
    z rozporządzeniem 1106/2012”;
  - art. 47e ust. 1 pkt 3: to samo dla broni alarmowej i sygnałowej;
  - art. 63 (informacje o broni), art. 84 ust. 2 pkt 5 i 6 (kody państw wywozu, przywozu i tranzytu), art. 109
    (dwukrotnie: państwo nabycia w historii broni, państwo wydania zezwolenia na wywóz).
- Na obowiązku oznakowania stoi art. 135 ust. 1: kto w działalności gospodarczej „nie dopełnia obowiązku
  oznakowania broni”, podlega grzywnie, karze ograniczenia wolności albo pozbawienia wolności do lat 2 (ust. 3:
  wersja nieumyślna).
- Rozporządzenie wykonawcze Komisji 2020/1470 art. 3: „Rozporządzenie (UE) nr 1106/2012 traci moc ze skutkiem od dnia
  1 stycznia 2021 r.” Akt nie ma klauzuli odczytu odesłań ani tabeli korelacji; nowa nomenklatura państw jest
  w załączniku do 2020/1470.
- Odesłanie wpisano też po uchyleniu: nowelizacja DU/2021/1329 (ustawa z 24.06.2021, w mocy od 4.08.2021) dodała
  art. 47e z formułą „zgodnie z rozporządzeniem 1106/2012”. Nowelizacja DU/2026/471 (ustawa z 13.03.2026) zmieniła
  art. 44 (nowy ust. 2aa o głębokości oznakowania) i zostawiła ust. 2 pkt 2 bez zmian.
- Skutek praktyczny: nazwy i kody państw w obu aktach są w dużej części te same, więc wytwórca zwykle oznakuje broń
  tak samo. Znamię przepisu karnego (art. 135 w związku z art. 44) odsyła jednak do aktu, który od sześciu lat nie
  obowiązuje, a przy państwach, których nazwy lub kody zmieniono po 2012 r., odesłanie nie daje odpowiedzi.
- Lista robocza klasyfikowała ten wiersz (#213) jako „historyczny”. Przy czytaniu okazało się, że odesłanie
  działa w przepisach obowiązujących.

### D8 #29. Ustawa o administrowaniu obrotem towarowym z zagranicą, art. 39a: kara pieniężna 60 % wartości celnej dla importera nasion konopi za niedopełnienie czynności z art. 17a ust. 2 rozporządzenia 245/2001, uchylonego w 2008 r.; następca uchylony w 2016 r. bez klauzuli odczytu

- Art. 39a ust. 1 pkt 1 i 2 (tekst ujednolicony Kancelarii Sejmu z 30.08.2019, bez późniejszych zmian według ELI):
  karze pieniężnej podlega importer nasion konopi nieprzeznaczonych do siewu (CN 1207 99 91), który „nie poddaje ich
  czynnościom, o których mowa w art. 17a ust. 2 rozporządzenia Komisji (WE) nr 245/2001” albo nie przekazuje
  dokumentów potwierdzających te czynności. Ust. 2: kara wynosi 60 % wartości celnej przywiezionych nasion; ust. 3:
  ustala ją Dyrektor Generalny KOWR.
- 245/2001 uchyliło rozporządzenie 507/2008 (art. 18, z tabelą korelacji w zał. III). 507/2008 uchyliło
  z kolei rozporządzenie delegowane 2016/1237 (art. 12; CELLAR: koniec mocy 507/2008 5.08.2016), bez klauzuli odczytu
  i bez tabeli. Warunki przywozu konopi są dziś w art. 189 rozporządzenia 1308/2013 i art. 9 rozporządzenia
  2016/1237. Łańcuch korelacji urywa się więc na drugim ogniwie.
- Nowelizacja DU/2017/624 (w mocy od 1.09.2017) zmieniła w art. 39a ust. 3 i 4 organ (Dyrektor Generalny KOWR zamiast
  Prezesa ARR), a odesłanie do 245/2001 w ust. 1 zostawiła. Wtedy 245/2001 nie obowiązywało od dziewięciu lat,
  a 507/2008 od roku.
- Znamię kary pieniężnej opisano wyłącznie przez przepis aktu, który nie obowiązuje od 2008 r. Lista robocza
  oznaczyła ten wiersz (#167) jako „historyczny”.

### D8 #30. Ustawa o międzynarodowym przemieszczaniu odpadów: cała ustawa (32 odesłania), w tym kary pieniężne do 1 000 000 zł z art. 32, opiera się na rozporządzeniu 1013/2006, które od 21.05.2026 nie ma zastosowania (zastąpione przez 2024/1157)

- Ustawa (t.j. DU/2024/746; według ELI bez zmian po 2024 r.) powołuje 1013/2006 32 razy. Art. 32 ust. 2:
  Wojewódzki Inspektor Ochrony Środowiska nakłada karę od 10 000 do 1 000 000 zł na zgłaszającego, „który dokonał
  przemieszczania odpadów w sposób, o którym mowa w art. 2 pkt 35 rozporządzenia nr 1013/2006”, w tym na
  organizatora przemieszczania „w rozumieniu art. 2 pkt 35 lit. f lub g”. Art. 31 to wykroczenia (areszt, grzywna).
- Rozporządzenie 2024/1157 art. 85: 1013/2006 traci moc z dniem 20.05.2024, ale stosuje się je do 21.05.2026
  (art. 37 do 21.05.2027, art. 51 do 31.12.2025; dawne zgłoszenia według starych przepisów). Ust. 8: odesłania
  czyta się według tabeli korelacji w zał. XIII. Nowe rozporządzenie stosuje się od 21.05.2026 (art. 86).
- Korelacja działa: art. 2 pkt 35 odpowiada art. 3 pkt 26 nowego aktu, a lit. f i g mają tam analogiczną treść
  (naruszenie wymienionych artykułów; odpady z „zielonej listy” niezgodne z art. 18 i zał. VII). Problem jest więc
  słabszy niż w #24 czy #28. Pozycję liczymy ze względu na skalę: cała ustawa i jej sankcje odsyłają do
  nieobowiązującego aktu.
- Żadna ustawa w korpusie nie powołuje 2024/1157. 1013/2006 powołują też: ustawa o odpadach (3 razy), o zużytym
  sprzęcie elektrycznym i elektronicznym (5), o gospodarce opakowaniami (3), Prawo geologiczne i górnicze,
  o transporcie drogowym, o zapobieganiu zanieczyszczaniu morza i przepisy wprowadzające KAS (po 1 razie).
  Nie czytaliśmy tych odesłań jednostka po jednostce.
- Lista robocza nie miała tego aktu, bo CELLAR podaje dla 1013/2006 kilka dat końca mocy (19.05.2024, 31.12.2025,
  21.05.2026, 21.05.2027), a nasza procedura brała ostatnią. To luka metody: akty z odroczonym uchyleniem trzeba
  sprawdzić osobno (zapisane w „Do zrobienia”).
- Pozostałe ustawy z 1013/2006 (przeczytane 11.12.2026, 18:55):
  - zużyty sprzęt elektryczny i elektroniczny (t.j. DU/2024/573) art. 83 ust. 1: używany sprzęt uznaje się za
    zużyty, a jego przemieszczanie za nielegalne „w rozumieniu art. 2 pkt 35 rozporządzenia nr 1013/2006”; ust. 2
    stosuje do niego art. 24 i 25 tego rozporządzenia; art. 9: wywóz odpadów ze sprzętu według 1013/2006 i 1418/2007;
  - gospodarka opakowaniami (t.j. DU/2026/619) art. 24: dokumenty eksportu i wewnątrzwspólnotowej dostawy odpadów
    opakowaniowych do recyklingu na podstawie dokumentów z zał. IA, IB lub VII do 1013/2006 i oświadczenie
    o przemieszczeniu „zgodnie z przepisami rozporządzenia 1013/2006” (podstawa rozliczenia recyklingu);
  - odpady (t.j. DU/2026/1328) art. 160 ust. 1 pkt 2 lit. b: kontrola przyjmowanych odpadów według dokumentów
    wymaganych przez 1013/2006;
  - pozostałe (Prawo geologiczne i górnicze, transport drogowy, zapobieganie zanieczyszczaniu morza, KAS) tylko
    w tytułach innych aktów albo w wykazach.
  Wszędzie działa tabela korelacji 2024/1157 (zał. XIII); ustawy o odpadach i o opakowaniach zmieniano w 2026 r.
  (teksty jednolite z 2026 r.), a nadal nie powołują 2024/1157.

### D8 #31. Ustawa o rybołówstwie morskim: punkty za poważne naruszenia, zawieszenie i cofnięcie licencji, oznakowanie statków i dziennik połowowy według rozporządzenia wykonawczego 404/2011, które od 10.01.2026 nie obowiązuje (2025/2196, bez klauzuli odczytu)

- Ustawa (t.j. DU/2025/590, według ELI bez zmian w 2025 i 2026 r.) powołuje 404/2011 23 razy, m.in.:
  - art. 79 ust. 1–4: punkty za poważne naruszenia przyznaje się armatorowi i kapitanowi „w liczbie określonej
    w załączniku XXX do rozporządzenia nr 404/2011”, a punkty „o których mowa w art. 126 ust. 1”;
  - art. 35 ust. 2, art. 36, art. 37 ust. 1 i art. 82 ust. 1: odmowa wydania, zawieszenie i cofnięcie licencji
    połowowej oraz skutki dla kapitana przy liczbie punktów „o której mowa w art. 129 ust. 1” lub „ust. 2” 404/2011;
  - art. 20 ust. 4 (oznakowanie statku według art. 6), art. 39 i 42 (treść licencji i specjalnego zezwolenia według
    zał. II i III), art. 68–69 (dziennik połowowy, art. 39), art. 71 (przeliczniki z zał. XIII–XV), art. 105, 107–109
    (kompetencje inspektorów, w tym zatrzymanie statku „o ile nie zachodzą okoliczności z art. 103”).
- Rozporządzenie wykonawcze 2025/2196 art. 79: „Rozporządzenie wykonawcze Komisji (UE) nr 404/2011 traci moc”;
  przejściowo stosuje się tylko art. 10 i 71–77 (do 10.01.2027) oraz art. 61–63 (do 10.01.2028). Akt nie ma klauzuli
  odczytu odesłań ani tabeli korelacji (sprawdziliśmy tekst PL w CELLAR). Według motywów rozporządzenia
  delegowanego 2025/1766 punkty przypisuje się teraz według załącznika III do rozporządzenia 1224/2009.
- Przepisy o punktach i licencjach to sankcje administracyjne o dużym ciężarze (zawieszenie, cofnięcie licencji).
  Ich miara (liczba punktów, progi z art. 129) jest dziś w ustawie opisana wyłącznie numerami aktu, który od
  10.01.2026 nie obowiązuje.
- Lista robocza nie miała tego aktu z tego samego powodu co #30 (kilka dat końca mocy w CELLAR).
- Art. 109 ust. 2 (zatrzymanie statku „o ile nie zachodzą okoliczności z art. 103 rozporządzenia nr 404/2011”)
  dostał obecne brzmienie w nowelizacji DU/2023/1273, przed uchyleniem. 404/2011 wymieniają też w art. 1 (zakres,
  właściwość organów) ustawa o organizacji rynku rybnego (t.j. DU/2023/2045) i ustawa o jakości handlowej
  (t.j. DU/2023/1980, art. 1 pkt v); tam to tylko wykazy aktów.

## Przeczytane, słabsze (nie numerujemy)

- Rejestr Unii 389/2013 (uchylony przez 2019/1122, CELLAR: koniec mocy 31.12.2025): ustawa o systemie zarządzania
  emisjami art. 2 pkt 3a i 24a (jednostki z Kioto lCER i tCER, dziś bez znaczenia), ustawa o obrocie instrumentami
  art. 3 pkt 28c (międzynarodowe jednostki emisji), ustawa AML art. 105 ust. 3 pkt 3 (krajowy administrator,
  „o którym mowa w art. 3 pkt 22” 389/2013; pojęcie jest też w 2019/1122). Odesłania nieaktualne, skutek
  praktyczny niewielki.

- Europejskie partie polityczne (DU/2019/37, nigdy niezmieniana): 19 odesłań do 1141/2014, które art. 48
  rozporządzenia 2025/2445 (wersja przekształcona z 26.11.2025) uchylił, z klauzulą korelacji (zał. III); nowe przepisy
  o finansowaniu stosuje się od roku budżetowego 2027. Każdy powołany przepis ma odpowiednik, ale pod innym numerem:
  Urząd art. 6 → 8, rejestr art. 7 → 9, „europejska partia polityczna” art. 2 pkt 3 → pkt 4, „europejska fundacja
  polityczna” art. 2 pkt 4 → pkt 6. Ustawa w art. 2 pkt 2 definiuje fundację przez „art. 2 pkt 4”, a ten numer
  w nowym rozporządzeniu definiuje partię. Zawsze trzeba czytać przez tabelę korelacji.
- Dowody osobiste (DU/2010/1131) art. 9a i 9b: punkt kontaktowy i zadania ministrów „na potrzeby” rozporządzenia
  2019/1157. Trybunał Sprawiedliwości unieważnił je w sprawie C-61/22 (21.03.2024; z wiedzy, nie sprawdzone
  w CURIA), utrzymując skutki do wejścia w życie nowego aktu. Rozporządzenie Rady 2025/1208 z 12.06.2025 (CELLAR)
  ma tę samą treść, ale nie wymienia 2019/1157 i nie ma tabeli korelacji. Ustawa (ostatnie zmiany 2025–2026, żadna
  w art. 9a–9b) nadal wskazuje stary akt. Przepisy organizacyjne, skutek mały.


- Ordynacja podatkowa (stan na 8.10.2026) art. 154a § 5 i 154b § 2: wniosek o doręczenie i informacja dla obcej
  władzy „według wzoru określonego w załączniku nr 3 do rozporządzenia Komisji (UE) nr 1156/2012”. Rozporządzenie
  wykonawcze 2015/2378 uchyliło je od 1.01.2016 z ogólną klauzulą „odesłania … rozumie się jako odesłania do
  niniejszego rozporządzenia” (art. 4). Formularz wniosku o doręczenie jest w nim nadal w załączniku III (CELLAR).
  Nieaktualne od dziesięciu lat, skutek praktyczny żaden.
- Prawo farmaceutyczne (stan na 27.11.2026) art. 51b ust. 7, 51g ust. 2, 75 ust. 6: „zbiór procedur dotyczących
  inspekcji i wymiany informacji, o którym mowa w art. 3 ust. 1 dyrektywy 2003/94/WE”. Dyrektywę zastąpiła 2017/1572
  (od 31.01.2022), którą ustawa w innym miejscu już powołuje (2 razy). Zbiór procedur Komisji istnieje dalej.

- Usługi płatnicze (t.j. DU/2026/623): 30 wzmianek o 924/2009, większość w tytule rozporządzenia 260/2012
  („zmieniającego rozporządzenie (WE) nr 924/2009”). Operatywne są art. 14 ust. 1 (zakres nadzoru KNF „zgodnie
  z rozporządzeniem … nr 924/2009”) i uprawnienia nadzorcze w art. 99, 102, 132z. Rozporządzenie 924/2009 zastąpił
  tekst jednolity 2021/1230 (art. 15, z korelacją). Treść ta sama, skutek żaden.

- Obrót instrumentami (stan na 8.10.2026) art. 3 pkt 4h: definicja skrótu „rozporządzenie 2017/571”
  (zastąpione przez 2025/1143, data końca mocy z CELLAR na liście roboczej: 22.11.2025). Poza definicją skrót
  w ustawie nie występuje, więc to martwa definicja.

- Inspekcja Ochrony Środowiska (t.j. DU/2024/425) art. 2 ust. 1 pkt 12 lit. d: kontrola przestrzegania
  rozporządzenia 689/2008 o wywozie i przywozie niebezpiecznych chemikaliów. Od 1.03.2014 zastąpiło je 649/2012
  (art. 30, z korelacją). Przepis kompetencyjny, nieaktualny od 12 lat.
- Poręczenia i gwarancje (t.j. DU/2024/291) art. 2 ust. 1 pkt 9a lit. b: definicja MŚP przez załącznik I do 702/2014.
  Tego rozporządzenia nie stosuje się do pomocy przyznawanej od 2023 r. (zastąpiło je 2022/2472 z taką samą definicją
  w zał. I). Skutek mały, jak w #18.

- Organizacja rynków owoców i warzyw, chmielu (t.j. DU/2023/1318) art. 20 ust. 1 pkt 5 i 7: nadzór IJHARS
  i deklaracje wg rozporządzenia 1850/2006 o certyfikacji chmielu (zastąpione przez 2024/602, koniec mocy 6.03.2024
  według listy roboczej); art. 23 ust. 1 pkt 2 lit. b: 1295/2008. Przepisy kompetencyjne, nie czytane głębiej.
- Niektóre zabezpieczenia finansowe (t.j. DU/2024/294) art. 2 ust. 1 pkt 4: wielostronne banki rozwoju z zał. VI
  dyrektywy 2006/48 (uchylonej przez 2013/36 od 1.01.2014; wykaz jest dziś w art. 117 rozporządzenia 575/2013).

- Odnawialne źródła energii (stan na 1.12.2026) art. 73 ust. 11 pkt 1 i art. 145 ust. 1 pkt 1: kryteria
  z dyrektywy 2009/28 (energia z OZE za granicą, certyfikat instalatora wg zał. IV). Dyrektywę zastąpiła 2018/2001,
  którą ustawa powołuje w innych miejscach (3 razy). Słabsze, bo dyrektywa ma korelację, a obie przesłanki są dziś
  w 2018/2001.

- Efektywność energetyczna (t.j. DU/2025/711) art. 8 ust. 4 pkt 4: zamówienia publiczne na opony w najwyższej klasie
  efektywności paliwowej z zał. 1 do 1222/2009. Rozporządzenie zastąpione przez 2020/740 od 1.05.2021; art. 17
  odsyła do tabeli korelacji w zał. VIII, a najwyższa klasa (A) jest w obu aktach. Słabsze.
- Promowanie energii z wysokosprawnej kogeneracji (t.j. DU/2025/602) art. 17 ust. 2 pkt 1: jednostki zagraniczne
  w aukcji, wysokosprawna kogeneracja „w rozumieniu dyrektywy 2012/27”. Dyrektywa uchylona od 12.10.2025 przez
  2023/1791 (art. 38, tabela korelacji w zał. XVII); definicja jest w art. 2 pkt 40 i zał. III nowej dyrektywy.
  Słabsze.

- Zapewnianie dostępności produktów i usług (DU/2024/731) art. 20 ust. 2 pkt 4: wśród aktów o prawach pasażerów
  wymienia TSI TAP 454/2011. Rozporządzenie 2026/253 art. 25 uchyla je bez tabeli, ale z ogólną klauzulą odczytu
  odesłań jako odesłań do nowego aktu; wyliczenie ma charakter informacyjny. Słabsze.
- Środki nadzwyczajne ograniczające ceny energii (t.j. DU/2024/1622, zmieniana jeszcze w 2026 r.) art. 2 pkt 2 lit. c:
  MŚP „w rozumieniu art. 2 pkt 1 rozporządzenia 2022/1854”. Rozporządzenie było czasowe i wygasło z mocy własnych
  przepisów; definicja da się odczytać z jego treści. Słabsze.
- Prawo ochrony środowiska art. 401c ust. 13 pkt 2: wsparcie NFOŚiGW „w szczególności” dla pomp ciepła spełniających
  kryteria oznakowania ekologicznego z decyzji 2007/742 (ważnej do 31.12.2016; następnych kryteriów dla pomp ciepła
  nie ma). Kryterium jest przykładowe („w szczególności”). Słabsze.

- Wiersze #129–#145 listy (przeczytane 11.12.2026, 17:20), wszystkie słabsze:
  - podatek akcyzowy (stan na 2.12.2026) art. 7 ust. 1: zadania biura łącznikowego ELO „o których mowa
    w rozporządzeniu 2073/2004”, uchylonym od 1.07.2012 przez 389/2012 (art. 36, z tabelą korelacji);
  - nasiennictwo art. 6 ust. 1 pkt 2 (w korpusie t.j. DU/2021/129): nazwy odmian według 637/2009; 2021/384 art. 8
    uchyla je bez klauzuli odczytu, ale zostawia dla nazw zgłoszonych przed 1.01.2022;
  - rybołówstwo morskie (t.j. DU/2025/590) art. 2 ust. 1 pkt 14 i dalsze: monitorowanie przypadkowych połowów waleni
    według 812/2004, uchylonego przez 2019/1241 (art. 39, ogólna klauzula odczytu); art. 73 ust. 1 pkt 1: program
    krajowy według 199/2008 (zastąpionego przez 2017/1004);
  - odnawialne źródła energii art. 177: powiadamianie Komisji o naruszeniach 714/2009 (2019/943 art. 70, korelacja);
  - uruchamianie środków z budżetu UE art. 9a ust. 3 (259/2008) i wspieranie rozwoju obszarów wiejskich art. 29
    ust. 2 pkt 1 (807/2014): przepisy dawnych okresów programowania; funkcjonowanie górnictwa węgla art. 18, 26
    (1407/2002, pomoc wygasła w 2010): historyczne;
  - substancje zubożające art. 2 ust. 4 pkt 1: 2015/2065 (formularz powiadomień o szkoleniach), zastąpione przez
    2025/1907 z tabelą korelacji (zał. VI); por. #10.
  - #130 (PAŻP, 552/2004), #137 (SG, 2007/2004), #138 (cudzoziemcy, 603/2013), #145 (AML, 389/2013) są już
    w #12, #19, #11 i wyżej.

- Wiersze #146–#175 (przeczytane 11.12.2026, 17:47), poza #167 (D8 #29) słabsze albo historyczne:
  - poręczenia i gwarancje art. 2: zał. I do 1388/2014 (wyłączenia blokowe dla rybołówstwa, wygasłe 31.12.2022;
    obok 702/2014, por. wyżej); rehabilitacja zawodowa art. 2b ust. 1 pkt 4: grupy z art. 5 zał. 1 do 800/2008
    (GBER do 30.06.2014) obok 651/2014, przepis o przetwarzaniu danych;
  - świadczenia opieki zdrowotnej art. 11 ust. 1a: minister liczy średnie koszty „o których mowa w art. 94 i 95
    rozporządzenia 574/72”; od 1.05.2010 te koszty reguluje 987/2009 (art. 63–64). Przepis kompetencyjny, słabszy;
  - transport drogowy art. 30 ust. 9 (ekopunkty 2327/2003, system wygasł w 2006 r.) i art. 30a (96/96 zmieniona 1999/52,
    certyfikaty CEMT): przepisy martwe albo opisowe;
  - chmiel art. 23 (1557/2006, 1952/2005; por. chmiel 1850/2006 wyżej); biokomponenty art. 28a (2009/28) i art. 2
    pkt 17a (rolnik według 73/2009): łańcuch korelacji 1307/2013, 2021/2115;
  - administrowanie obrotem z zagranicą art. 8j i 9 (3285/94, 519/94, 517/94, 384/96, 2026/97, 427/2003, 2603/69):
    obowiązki informacyjne celników wobec środków ochronnych z lat 1994–2004, dziś martwe; tekst nie był zmieniany
    od 2019 r.;
  - Narodowy Plan Rozwoju (DU/2004/1206; 1260/1999, 1164/94, 438/2001, 1386/2002), nadmierne zapasy (DU/2004/964;
    1972/2003, 60/2004, 100/72), jednostki doradztwa rolniczego art. 4 (1698/2005): okres akcesyjny i 2004–2013,
    historyczne;
  - #159 (Prawo celne, 1225/2009) to D8 #4.

- Wiersze #176–#215 (przeczytane 11.12.2026), poza #213 (D8 #28) słabsze albo historyczne:
  - uruchamianie środków UE, wspieranie obszarów wiejskich 2007–2013, ARiMR art. 31, finanse publiczne art. 5
    i 66a, zasady prowadzenia polityki rozwoju, rybactwo 2007–2013 (1290/2005, 1698/2005, 1974/2006, 883/2006,
    885/2006, 1122/2009, 65/2011, 73/2009, 1083/2006, 1198/2006, 1638/2006, 1080/2006, 1316/2013, 966/2012, 808/2014,
    1307/2013): zamykanie dawnych okresów programowania, historyczne;
  - szkody w środowisku art. 3 ust. 1 pkt 6 (259/93, zastąpione przez 1013/2006, por. D8 #30), przemieszczanie
    odpadów art. 2 (dyrektywa 2006/12, korelacja z 2008/98), środki ochrony roślin art. 15 (544/2011, 545/2011),
    nasiennictwo (decyzja 2010/680), Prawo restrukturyzacyjne art. 149 (659/1999, kodyfikacja 2015/1589):
    słabsze, z korelacją albo bez skutku;
  - przepisy przejściowe: handel uprawnieniami art. 124 (601/2012, 389/2013), dystrybucja ubezpieczeń art. 102
    (1031/2010), systemy oceny zgodności art. 132 (2004/108), inwestycje w elektrownie szczytowo-pompowe art. 42
    (2022/2577, przepis terminowy); Prawo komunikacji elektronicznej art. 1 (107/2009 w wykazie wdrażanych aktów);
    mObywatel art. 7b (2021/953, por. odrzucone).

- Wyroby budowlane (t.j. DU/2021/1213, bez zmian od 2021 r.): 26 odesłań do 305/2011. Rozporządzenie 2024/3110 art. 94
  uchyla je od 8.01.2026 z wyjątkiem m.in. art. 2, 4–9, 11–18 i zał. III i V (do 8.01.2040), z tabelą korelacji
  (zał. XI); art. 95 zachowuje punkty kontaktowe i wyznaczone JOT. Odesłania ustawy do art. 10, 29, 30, 59 i zał. IV
  dotyczą przepisów już uchylonych, ale przejściowo pokrytych. Kara z art. 36d (deklaracja właściwości użytkowych,
  art. 4–7) stoi na przepisach, które nadal obowiązują. Słabsze; ustawa w ogóle nie powołuje 2024/3110.

## Odrzucone po przeczytaniu (przykłady)

- Ustawa o tachografach art. 1 ust. 1 pkt 2 lit. b i dalsze: załącznik 1B do 3821/85 celowo, bo rozporządzenie
  165/2014 utrzymuje go dla tachografów cyfrowych pierwszej generacji.
- Prawo komunikacji elektronicznej art. 285 ust. 5 i dalsze: 531/2012 jest w tytule rozporządzenia 2015/2120
  („…a także rozporządzenie (UE) nr 531/2012”); ustawa COVID art. 15zzzzlg: 216/2008 w tytule 965/2012;
  ustawa o efektywności energetycznej art. 36 ust. 2 pkt 2: decyzje 2001/681/WE i 2006/193/WE w tytule EMAS.
- Prawo komunikacji elektronicznej art. 422 ust. 1 pkt 4 i 6: obok rozporządzeń 2019/1782 i 2019/2021 wymienia
  uchylone 278/2009 i 642/2009. Prawdopodobnie celowo (kontrola wyrobów wprowadzonych do obrotu przed zmianą);
  nie zaliczamy.
- Odesłania do perspektyw finansowych 2007–2013 (1083/2006, 1198/2006) w przepisach o zamykaniu programów,
  rozporządzenie 2021/953 (zaświadczenia COVID) w aplikacji mObywatel: historyczne, celowe.
- Ochrona roślin przed agrofagami (t.j. DU/2023/301) art. 81 ust. 1–9: delegacje do rozporządzeń ministra dla
  „przepisów wydanych na podstawie dyrektywy 2000/29”. Ustawa uchwalona 13.02.2020, po uchyleniu dyrektywy
  (14.12.2019), sama powołuje 2016/2031 jako akt uchylający. Celowy przepis o aktach wykonawczych Komisji
  wydanych jeszcze na podstawie dyrektywy; nie zaliczamy.

## Do zrobienia

Pozostałe pary z `results/d8_worklist.md` (ok. 110 z wpisem „operative”; przeczytane: F-gazy #10, Dublin/Eurodac #11,
przestrzeń powietrzna #12, aukcje ETS #13, oznaczenia geograficzne #14, TEN-T #15, Prawo farmaceutyczne/2001/82 #16, zwierzęta domowe 576/2013 #17; prekursory już w #5; de minimis 1407/2013 bez wady: art. 24 ust. 13 ustawy o gospodarowaniu nieruchomościami rolnymi SP już na 2023/2831, DU/2014/1146 dotyczy projektów 2014–2020, DU/2020/1086 to wygasła pomoc covidowa). Europejskie partie 1141/2014 i dowody osobiste 2019/1157 przeczytane (słabsze). ARiMR 70/2001 #18, Frontex 2007/2004/863/2007 #19, obligacje 44/2001 to #2 (duplikat usunięty), tachografy odrzucone, Prawo energetyczne 715/2009 #20. Ordynacja 1156/2012 i PF 2003/94 słabsze. Bezpieczeństwo żywności 882/2004 #21. Usługi płatnicze 924/2009 słabsze, żywność 1881/2006 dopisane do #21. Jakość handlowa 543/2008 #22, obrót 2017/571 słabsze. PE 1348/2014 #23, PF 99/468 dopisane do #16. Wiersze #54–#83: F-gazy (#10) i prekursory (#5) już opisane; IW 576/2013 → #17, EUROSUR → #19, ochrona zwierząt 543/2008 → #22, IOŚ 689/2008 i poręczenia 702/2014 słabsze. Prawo lotnicze 1034/2011 i 1035/2011 #24, rynki owoców i zabezpieczenia finansowe słabsze. ODR 524/2013 #25 (trzy ustawy). AML 2015/847 #26, OZE 2009/28 słabsze. Efektywność 1222/2009 i kogeneracja 2012/27 słabsze, elektromobilność 661/2009 #27, ochrona roślin 2000/29 art. 81 odrzucone (celowe), substancje zubożające 1497/2007 dopisane do #10. Dostępność 454/2011, ceny energii 2022/1854, POŚ 2007/742 słabsze; #122 to #14; #125, #126, #139 (1031/2010) w #13; bezpieczeństwo żywności 509/2006, 510/2006, 2007/275 dopisane do #21. Wiersze #129–#145 słabsze albo już opisane. Wytwarzanie broni 1106/2012 #28 (wiersz #213, oznaczony jako historyczny). Wiersze #146–#175: administrowanie obrotem 245/2001 #29 (wiersz #167), reszta słabsza. Wiersze #176–#215 słabsze; przy okazji D8 #30 (przemieszczanie odpadów, 1013/2006, spoza listy). Lista D8 przeczytana do końca. Akty z odroczonym uchyleniem (status.json, eov_all: kilka dat, najpóźniejsza przed 9999): 93 akty mają kilka dat, ale większość kończy się na 9999-12-31 (zmiany częściowe). Uchylone etapami i powoływane w korpusie: 1013/2006 (#30), 305/2011 wyroby budowlane (34 odesłania, w tym 26 w DU/2004/881; daty 7.01.2026 i 7.01.2040), 404/2011 kontrola rybołówstwa (27, głównie DU/2015/222; 9.01.2026–10.01.2028), 889/2008 rolnictwo ekologiczne (2, do 31.12.2027); 1901/2006 i 715/2007 mają daty przyszłe (2028, 2030). 305/2011 słabsze, 404/2011 #31, 889/2008 dopisane do #21, ustawy z 1013/2006 dopisane do #30. Następne: pozostałe ustawy z 1013/2006 (odpady, ZSEE, opakowania).

Prawo farmaceutyczne → 2001/82: przeczytane, #16.
