# D6: semantyka kodeksów (SubQ Savant 1.4, cały tekst w jednym zapytaniu)

Metoda: `tools/d6_savant.py` wysyła cały tekst ujednolicony Kancelarii Sejmu (PDF `-U`, bez stopek stron)
do Savanta (okno 4M, `reasoning_effort=high`). Prompt każe szukać tylko wad widocznych w samym akcie (sprzeczne
liczby i terminy, odesłania wewnętrzne do jednostek nieistniejących, kolizje bez reguły, niespójne pojęcia),
z dosłownymi cytatami. Surowe odpowiedzi są w `results/d6/<ELI>.json`. Model tylko wskazuje: każdą pozycję czytamy
w tekście i jej historii, a do raportu trafiają wyłącznie potwierdzone (opisane w `d3_findings.md` lub tutaj).

## Kodeks pracy (DU/1974/141), 2026-12-11

Koszt 0,018 $ (127 652 tokeny wejścia, prawie całe z cache po zerwanym pierwszym zapytaniu; 34 226 tokenów
wyjścia, z tego 33 282 rozumowania), 301 s. 6 pozycji:

| # | Wskazanie | Werdykt |
|---|-----------|---------|
| 0 | art. 304² → art. 217 § 2 (art. 217 nie ma paragrafów) | **Trafienie znane:** D3 #1, znalezione wcześniej detektorem. Dobry test czułości. |
| 1 | art. 138 § 5 → art. 130 § 2 zdanie drugie (uchylone) | **Potwierdzone, nowe:** D3 #38. Zdanie uchylone 30.11.2006 (DU/2006/1587). |
| 2 | art. 63² § 5 vs § 7 (wygaśnięcie umowy po śmierci pracodawcy) | Odrzucone: § 7 to reguła szczególna dla umów terminowych („Jeżeli termin rozwiązania umowy … przypada po upływie 30 dni”), lex specialis wprost z tekstu. |
| 3 | art. 36 § 1 pkt 2 vs pkt 3 (okresy wypowiedzenia) | Odrzucone: drabinka progów „co najmniej”; stosuje się próg najwyższy, przyjęta technika. |
| 4 | art. 93 § 2 pkt 2 vs pkt 3 (odprawa pośmiertna) | Odrzucone: jak wyżej. |
| 5 | art. 130 § 1 pkt 2 vs § 2 (święto w sobotę) | Odrzucone: § 2 wprost obejmuje każde święto „w innym dniu niż niedziela”, więc i w sobotę. To reguła celowa, a nie sprzeczność z metodą liczenia z § 1. |

Precyzja na tym kodeksie: 2 z 6 trafne (1 nowe). Fałszywe alarmy to przewidywalny typ (drabinki progów,
lex specialis), łatwy do odsiania przy czytaniu.

## Kodeks postępowania administracyjnego (DU/1960/168), 2026-12-11

Koszt 0,029 $ (59 578 tokenów wejścia, 45 762 wyjścia), 337 s. 8 pozycji, z nich 1 potwierdzona wada i 1 drobna
niespójność terminologiczna.

### D6 #1. KPA art. 189k § 4: ulgi w karach administracyjnych dla pomocy publicznej odsyłają do „§ 3 pkt 2” (pomoc de minimis) zamiast do listy ulg w § 1, błąd przy przepisywaniu wzoru z ustawy o finansach publicznych

- **Przepis** (dodany ustawą z 7.04.2017, DU/2017/935, w życiu od 1.06.2017; § 3 i § 4 bez zmian, tekst
  ujednolicony 2025-12-12): „§ 4. W przypadku pomocy publicznej określonej w § 3 pkt 3 lit. a i b ulgi, o których
  mowa w § 3 pkt 2, mogą być udzielane, jeżeli w przepisach odrębnych zostały określone szczegółowe warunki
  udzielania tej pomocy […]”.
- **Co jest pod adresem:** § 3 pkt 2 to nie ulgi, tylko kategoria pomocy: ulgi, które „stanowią pomoc de minimis
  albo pomoc de minimis w rolnictwie lub rybołówstwie”. Ulgi wylicza § 1 (odroczenie, raty, umorzenie kary,
  umorzenie odsetek), a § 3 sam mówi „może udzielać określonych w § 1 ulg”.
- **Skąd błąd:** to zdanie przepisano z ustawy o finansach publicznych, art. 64 ust. 3: „W przypadku pomocy
  publicznej określonej w ust. 2 pkt 3 lit. a i b ulgi, o których mowa w ust. 1 pkt 2, mogą być udzielane […]”.
  Tam ust. 1 pkt 2 to właśnie ulgi udzielane na wniosek, a ust. 2 odsyła do nich tak samo („określonych w ust. 1
  pkt 2 ulg”). Przy przenoszeniu do KPA „ust. 2” zamieniono na „§ 3”, ale „ust. 1 pkt 2” na „§ 3 pkt 2” zamiast
  na „§ 1”. Ustawa o dozorze technicznym (art. 55d ust. 2) ma to samo zdanie z poprawnym odesłaniem do listy ulg
  (art. 55a ust. 1).
- **Skutek:** dosłownie § 4 dotyczy ulg „stanowiących pomoc de minimis” w sytuacji pomocy publicznej
  z lit. a i b, czyli pustego zbioru. Warunek „szczegółowych warunków w przepisach odrębnych” dla pomocy na
  klęski i zaburzenia w gospodarce działa tylko przy wykładni korygującej. Błąd w tekście od 1.06.2017, mimo że
  art. 189k nowelizowano w 2018, 2020 i 2025 r. (§ 4a, § 2a–2f).

### Pozostałe pozycje KPA

| # | Wskazanie | Werdykt |
|---|-----------|---------|
| 1 | art. 124 § 2 vs art. 126 → art. 107 § 4 (uzasadnienie postanowienia) | Odrzucone: art. 126 stosuje art. 107 § 4 „odpowiednio”, a art. 124 § 2 jest regułą szczególną dla postanowień zaskarżalnych. |
| 2 | art. 145a–145b vs art. 148 (początek biegu miesięcznego terminu) | Odrzucone: różne podstawy wznowienia, przepisy szczególne z własnym początkiem terminu. |
| 3 | „skarga o wznowienie” (art. 145a § 2, 145aa § 2, 145b § 2) vs „podanie o wznowienie” (art. 148) | **Drobne, terminologia:** ten sam środek nazwany dwojako; „skarga” to słownictwo postępowania sądowego. Bez skutku dla stosowania. Nie sprawdzaliśmy, czy literatura to opisała. |
| 4 | art. 16 § 3 vs art. 127a § 2 („prawomocna” po zrzeczeniu się odwołania) | Nie zaliczamy: to spór o pojęcie prawomocności (art. 127a dodano w 2017 r.), a nie wada redakcyjna widoczna z tekstu. Nie rozstrzygamy. |
| 5 | art. 44 § 1 vs § 2 (14 dni przechowania, 7 dni na odbiór) | Odrzucone: powtórne zawiadomienie (§ 3) domyka konstrukcję; to typowa procedura awizo. |
| 6 | art. 51 § 1 vs § 2 (obszar obowiązku stawiennictwa) | Odrzucone: § 2 to rozszerzenie wprost. |
| 7 | art. 55 § 1 vs art. 91 § 2 (wezwanie telefoniczne vs na piśmie) | Odrzucone: art. 91 § 2 jest regułą szczególną dla rozprawy. |

## KC, KK, KPK, KPC (2026-12-11)

Pierwszy bieg z `max_tokens=64000` w czterech kodeksach skończył się `length`: cały limit poszedł na rozumowanie,
odpowiedzi nie było (koszt ~0,22 $, pliki `*.len64k.json`). Drugi bieg z limitem 200 000:

| Kodeks | Wejście | Wyjście | Czas | Koszt | Wskazań |
|--------|---------|---------|------|-------|---------|
| KC (DU/1964/93) | 166 136 | 55 366 | 475 s | 0,044 $ | 8 |
| KK (DU/1997/553) | 104 291 | 53 256 | 346 s | 0,028 $ | 9 |
| KPK (DU/1997/555) | 262 078 | 100 700 | 1373 s | 0,077 $ | 7 |
| KPC (DU/1964/296) | 411 847 | 71 107 | 656 s | 0,077 $ | 6 |

### D6 #2. KC art. 860 § 4 (od 1.11.2028): „Czynności, o których mowa w § 1” zamiast w § 3; zdanie skopiowane z art. 7¹ KSH bez przenumerowania

- **Przepis** (dodany ustawą z 13.03.2026 o zmianie ustawy o CEIDG, DU/2026/507, art. 2; w życiu od 1.11.2028
  według tekstu ujednoliconego): „§ 3. Jeżeli przepis ustawy tak stanowi, zawarcie umowy spółki lub wykonanie innej
  czynności dotyczącej spółki może nastąpić także z wykorzystaniem wzoru umowy lub innych wzorów udostępnionych
  w systemie teleinformatycznym [CEIDG]. § 4. Czynności, o których mowa w § 1, są wykonywane w systemie
  teleinformatycznym [CEIDG] […]”.
- **Co jest pod adresem:** § 1 art. 860 to definicja umowy spółki cywilnej („Przez umowę spółki wspólnicy
  zobowiązują się dążyć do osiągnięcia wspólnego celu…”). Nie wymienia żadnych czynności. Czynności z wykorzystaniem
  wzorów są w § 3.
- **Skąd błąd:** to samo zdanie jest w KSH art. 7¹ § 2 („Czynności, o których mowa w § 1, są wykonywane w systemie
  teleinformatycznym…”), gdzie § 1 to właśnie przepis o wzorcach. W KC przepis o wzorach dostał numer § 3, bo
  § 1 i § 2 były zajęte, a odesłanie przepisano bez zmiany. Błąd jest w tekście ustawy ogłoszonym w Dz. U.
  (DU/2026/507), nie tylko w tekście ujednoliconym.
- **Skutek:** dosłownie § 4 kazałby zawierać każdą umowę spółki cywilnej w systemie CEIDG. Do 1.11.2028 jest czas
  na poprawkę.

### D6 #3. KPK: przepisy o doręczaniu aktu oskarżenia e-mailem (2021) nie zgrane z uchwalonym wcześniej brzmieniem art. 131 od 1.10.2029 (e-doręczenia)

- **Kolejność zdarzeń:** ustawa o doręczeniach elektronicznych (DU/2020/2320) nadała art. 131 KPK nowe brzmienie
  (data wejścia kilka razy przesuwana, dziś 1.10.2029): § 1 pkt 1 to „adres do doręczeń elektronicznych”, a
  operator pocztowy przechodzi do § 1a pkt 2. Ta sama ustawa przepięła bliźniacze odesłanie w art. 132 § 1a („za
  pośrednictwem operatora, o którym mowa w art. 131 § 1a pkt 1 lub 2”) i zamieniła „odpis” na „kopia” w art. 334
  § 2 pkt 2, art. 338 § 1 i § 1b. Potem ustawa DU/2021/1023 (w życiu od 22.06.2021) dodała art. 338 § 4 i 5
  oraz art. 334 § 2a w brzmieniu zgodnym z ówczesnym art. 131.
- **Art. 338 § 5:** „O dacie doręczenia odpisu aktu oskarżenia oraz adresie poczty elektronicznej […] zawiadamia
  się adresata za pośrednictwem operatora pocztowego, o którym mowa w art. 131 § 1 pkt 1”. Od 1.10.2029 art. 131
  § 1 pkt 1 będzie mówił o adresie do doręczeń elektronicznych, a nie o operatorze pocztowym. Tekst ujednolicony
  nie oznacza art. 338 § 5 jako zmienianego, więc żadna z ustaw przesuwających termin e-doręczeń
  (2021, 2022, 2023) tego nie poprawiła.
- **Terminologia:** art. 334 § 2a („Odpisy aktu oskarżenia, o których mowa w § 2 pkt 2”) i art. 338 § 4 („Odpis
  aktu oskarżenia w postaci elektronicznej”) zostaną przy „odpisie”, podczas gdy § 2 pkt 2 i art. 338 § 1 od 2029
  mówią o „kopii”.
- **Skutek:** od 1.10.2029 odesłanie w art. 338 § 5 wskaże jednostkę o innej treści. To typowa wada koordynacji
  dwóch nowelizacji, z których późniejsza pisała do brzmienia, które już miało zniknąć.

### D6 #4. KK art. 43 § 1a: okres obowiązku zgłaszania się (3–12 miesięcy) nie obejmuje obowiązku z art. 41a § 1a, dodanego w 2023 r.

- **Przepisy:** art. 43 § 1a (od 1.07.2015, DU/2015/396): „Obowiązek, o którym mowa w art. 41a § 1 zdanie drugie
  i § 2 zdanie drugie, orzeka się w miesiącach, najkrócej na 3 miesiące, najdłużej na 12 miesięcy.” Art. 41a § 1a
  (od 1.10.2023, DU/2022/2600, art. 1 pkt 10): obligatoryjny zakaz na wniosek pokrzywdzonego przy przestępstwie
  przeciwko wolności seksualnej; zdanie drugie: „Zakaz lub nakaz może być połączony z obowiązkiem zgłaszania się
  do Policji lub innego wyznaczonego organu w określonych odstępach czasu […]”.
- **Luka:** ten sam obowiązek z § 1a zdanie drugie nie ma w art. 43 § 1a ram czasowych. DU/2022/2600 zmieniała
  w KK art. 40, 41, 41a, 42 i 43a i dodała art. 43ba, ale art. 43 § 1a nie.
- **Skutek:** sąd orzekający obowiązek zgłaszania się przy zakazie z § 1a nie ma ustawowego minimum i maksimum,
  które obowiązują przy identycznym obowiązku z § 1 i § 2 (stosowanie per analogiam albo ogólnych ram art. 43
  § 1). Od 1.10.2023.

### D6 #5. (drobne) KPK art. 232b § 3: „Na postanowienie, o którym mowa w ust. 2” w kodeksie, który dzieli artykuły na paragrafy

Art. 232b (przekazywanie zajętych przedmiotów w stanie epidemii) dodała ustawa COVID z 2.03.2020 (DU/2020/568,
w życiu od 31.03.2020 według ELI). Chodzi o § 2. Błąd oznaczenia bez wątpliwości co do celu.

### D6 #6. (drobne) KPC art. 959 i 960: „dwóch / trzech artykułów poprzedzających” obejmuje uchylony art. 957

Odesłania liczone pozycyjnie („w myśl dwóch artykułów poprzedzających”, „na podstawie trzech artykułów
poprzedzających”) wskazują dziś art. 957 (uchylony), 958 i 959. Treść da się odtworzyć, ale odesłanie
pozycyjne jest kruche: po uchyleniu art. 957 wskazuje przepis bez treści.

### Pozostałe pozycje

- **Trafienie znane:** KPC art. 598⁵ § 3 → art. 328 § 1¹ (D3 #34). Savant znalazł więc 2 z 2 znanych wad
  w kodeksach, w których je mieliśmy (KP #1, KPC #34).
- **Obserwacja (tekst ujednolicony, nie ustawa):** w KK art. 178 § 1a tekst ujednolicony Kancelarii Sejmu
  (stan 2026-11-23) zaczyna się od „§ 1a.Błąd! Nie zdefiniowano zakładki.) Skazując sprawcę, który popełnił
  przestępstwo o kreślone…”: pozostałość pola Worda zamiast odnośnika i rozerwany wyraz. Treść ustawy jest
  w porządku. Do listy błędów ISAP (M1).
- **Odrzucone jako celowe konstrukcje** (przepis szczególny, drabinka progów, różne instytucje): KC art. 247 vs
  325 § 2 (wyjątek „pomimo”), 100 vs 109² (prokura), 805 § 4 vs 385⁵, 1034 § 2 vs 1034², 709¹ vs 709¹⁸, 554 vs 568,
  61 § 1 vs § 2; KK art. 41a § 1 vs § 1a, 60 § 6, 57 § 3 vs § 7, 43a § 2–4, 178 § 1a pkt 1–2, 34 § 1a vs 323 § 3;
  KPK art. 90 § 3, 156a, 217 § 4 vs 230 § 1; KPC art. 754 vs 733, 398²², 518¹ vs 767³ᵃ, 458⁵ vs 458¹⁵.
- **Obserwacja, nie zaliczamy:** KPC art. 125² § 1 („3 dni”) i art. 128 § 4 („3 dni robocze”) dla podobnych
  sytuacji (dokument poza portalem); różne przypadki, różny sposób liczenia.

## Druga fala: KRO, KW, KPSW, KM, KKS, KKW, Kodeks wyborczy, KSH, Ordynacja podatkowa (2026-12-11)

Ten sam prompt, `reasoning_effort` high, `max_tokens` 200000, 6 zapytań równolegle. 9 kodeksów, 3,28 mln znaków
tekstu, koszt 0,43 $. 70 wskazań (KRO 3, KW 3, KPSW 12, KM 5, KKS 5, KKW 8, Kodeks wyborczy 12, KSH 12,
Ordynacja 10). Każde potwierdzone wskazanie przeczytano w tekście ujednoliconym i w ustawie, która je wprowadziła.

Przeniesione do D3 (odesłanie do jednostki uchylonej lub nieistniejącej): **D3 #39** Kodeks wyborczy art. 229 →
art. 69 § 3, **D3 #40** KSH art. 594 § 1 pkt 2 → art. 341 § 1 (bornDead, naprawa od 18.02.2027), **D3 #41**
Kodeks wyborczy art. 18a § 3 pkt 11 → „§ 19a”, **D3 #42** (drobne) KSH art. 630 → art. 632.

### D6 #7. KPSW art. 76 § 1: „notatki urzędowe, o których mowa w art. 37 § 2”, a od 9.11.2014 notatkę reguluje art. 37 § 12

- **Przepis** (brzmienie pierwotne z 2001 r., bez zmian w tym miejscu): „Sąd może odczytywać na rozprawie
  protokoły oględzin, przeszukania, zajęcia, zatrzymania przedmiotów, opinie, notatki urzędowe, o których mowa
  w art. 37 § 2, oraz inne dokumenty…”.
- **Historia celu:** pierwotny art. 37 § 2: „Czynności, z których nie sporządza się protokołu, a także inne
  zdarzenia […] utrwala się w aktach w formie notatki urzędowej…”. Ustawa z 4.04.2014 (DU/2014/579, art. 1
  pkt 2), w życiu od 9.11.2014, nadała art. 37 nowe brzmienie: § 2 mówi teraz „Z rozprawy sporządza się:
  1) protokół utrwalający przebieg rozprawy za pomocą urządzenia rejestrującego […] 2) protokół pisemny”, a
  zdanie o notatce urzędowej przeszło bez zmian do § 12. Art. 76 nie poprawiono.
- **Skutek:** odesłanie wskazuje jednostkę o zupełnie innej treści (protokoły rozprawy, nie notatki). Sens
  odtwarza się z kontekstu, ale to wada tego samego typu co D3: przeniesienie treści bez poprawienia odesłań,
  trwająca 12 lat.

### D6 #8. KKS art. 51 § 4: „środka zabezpieczającego określonego w art. 47 § 3”, a ta sama ustawa przeniosła go do § 4 (od 17.12.2005)

- **Przepisy:** ustawa z 28.07.2005 (DU/2005/1479), w życiu od 17.12.2005, w art. 47 nadała § 3 nowe brzmienie
  („Do środka karnego ściągnięcia równowartości pieniężnej przepadku przedmiotów stosuje się odpowiednio art. 31
  § 4 i art. 32”) i dodała § 4 („Przepadek przedmiotów […] można orzec tytułem środka zabezpieczającego…”).
  Ta sama ustawa nadała nowe brzmienie art. 51, z § 4: „Środka zabezpieczającego określonego w art. 47 § 3 nie
  można wykonać, jeżeli od uprawomocnienia się orzeczenia upłynęły 3 lata.”
- **Historia:** w brzmieniu pierwotnym (1999) środek zabezpieczający był w art. 47 § 3 („Tytułem środka
  zabezpieczającego można orzec przepadek przedmiotów…”), więc stary numer przepisano do nowego art. 51 § 4,
  choć ta sama nowelizacja przesunęła go do § 4.
- **Skutek:** od pierwszego dnia odesłanie wskazuje środek karny, nie zabezpieczający. Przepis o przedawnieniu
  wykonania środka zabezpieczającego dosłownie nie ma przedmiotu. Trwa 21 lat, mimo kilkudziesięciu nowelizacji.

### D6 #9. Kodeks wyborczy art. 195 § 2 pkt 1 lit. b i d: skrócenie terminów, których pod wskazanymi adresami już nie ma

- **Przepis:** przy skróceniu kadencji Sejmu „ustalone w kodeksie następujące terminy wykonania czynności
  wyborczych ulegają skróceniu: a) w art. 13 § 2 oraz art. 170 § 2 – do 38 dnia […], b) w art. 170 § 3,
  art. 204 § 2, 4 i 6 – do 34 dnia […], d) w art. 210 § 3 oraz art. 211 § 1 – do 25 dnia przed dniem wyborów”.
- **Lit. b:** w brzmieniu pierwotnym art. 170 § 2 dotyczył zgłoszenia sędziów przez Ministra Sprawiedliwości
  (52 dzień), a § 3 powołania komisji przez PKW (48 dzień). Ustawa z 26.01.2023 (DU/2023/497, art. 1 pkt 77)
  przepisała art. 170 § 1–4: powołanie przez PKW w 48 dniu jest teraz w § 2, a § 3 to zakazy dla członków
  komisji, bez żadnego terminu. Ta sama ustawa (pkt 85) nadała nowe brzmienie lit. b, zmieniając tylko „35” na
  „34”, z odesłaniem do art. 170 § 3. Odesłanie martwe od pierwszego dnia, a termin powołania komisji skraca
  się teraz przez lit. a do 38 dnia, nie do 34.
- **Lit. d:** art. 210 § 3 w brzmieniu pierwotnym określał termin („zaświadczenia Państwowej Komisji Wyborczej
  wydanego na wniosek […] złożony do 40 dnia przed dniem wyborów”). Ustawa z 11.07.2014 (DU/2014/1072), w życiu
  od 26.08.2014, nadała § 2 i 3 nowe brzmienie: § 3 to obowiązki informacyjne komisji, bez terminu. Część lit. d
  dotycząca art. 210 § 3 nie ma przedmiotu od 12 lat.
- **Skutek:** w przyspieszonych wyborach do Sejmu przepis o skróceniu terminów jest w części pusty, a w lit. b
  nie wiadomo, czy ustawodawca chciał skracać termin powołania okręgowych komisji do 34 czy do 38 dnia.
  Kalendarz wyborczy przy skróceniu kadencji to obszar, w którym jasność ma znaczenie praktyczne.

### D6 #10. (drobne) Kodeks wyborczy art. 53c § 2 nie uwzględnia zgłoszeń z art. 53b § 1a

Art. 53b § 1a (dodany DU/2023/497, od 31.03.2023) pozwala wyborcy, który po terminie z § 1 trafił na kwarantannę
lub izolację, zgłosić głosowanie korespondencyjne do 2 dnia przed wyborami. Art. 53c § 2 (brzmienie z 2020 r.)
każe pozostawić bez rozpoznania „zgłoszenie złożone po terminie, o którym mowa w art. 53b § 1”, bez wyjątku dla
§ 1a. Wykładnia celowościowa rozstrzyga sprawę, a przepis o kwarantannie ma dziś małe znaczenie, ale literalnie
zgłoszenie z § 1a spełnia przesłankę z art. 53c § 2.

### Pozostałe pozycje drugiej fali

- **Odrzucone: przepisy przejściowe wyczerpane.** Ordynacja podatkowa art. 325, 331 § 2, 338 § 2, 339, 340, 344
  odsyłają do przepisów później uchylonych (art. 22 § 4, 81 § 3, 250, 259, 279 i in.), ale to przepisy
  przejściowe i o wejściu w życie z 1997 r., które zadziałały raz, w 1998 r. Późniejsze uchylenie celu nie
  zmienia ich skutku. Tak samo KSH art. 631.
- **Odrzucone jako celowe konstrukcje** (przepis szczególny, odpowiednie stosowanie, różne instytucje): KRO art. 9
  § 2, 4 vs 9 § 1, 63 vs 64; KW art. 1 § 1 vs 24 § 1a, 2a vs 10 § 2, 19 vs 52; KPSW art. 82 § 3, 5 § 1 pkt 8 vs
  61, 46 vs 50, 57 vs 27, 96 § 1ad vs 1ag, 71 § 3, 118 vs 121, 32 vs 44, 45 vs 91; KM art. 195 vs 244, 97, 32, 29,
  315 vs 317; KKS art. 54, 39 vs 40, 56f, 125; KKW art. 43 § 15a–b, 118, 247 § 2, 92 vs 105a, 220, 43la, 76, 43lla;
  Kodeks wyborczy art. 342 vs 346, 47 § 1, 5 pkt 11, 377 vs 386, 227 vs 233 vs 440, 380 vs 434, 144 § 7 (komunikat
  z art. 143 § 3 to informacja komisarza w BIP); KSH art. 300⁶² § 3–4, 415, 434, 338, 576¹ vs 580¹¹, 2110 vs 2111,
  328⁶ § 5–6; Ordynacja art. 48 vs 50, 14b § 5e, 3 pkt 3 vs pkt 8, 67a.
- **Odrzucone, błąd modelu:** KSH art. 328⁶ („świadectwo rejestrowe” i „świadectwo rejestrowe” to ten sam termin).

## Podsumowanie drugiej fali

70 wskazań, 0,43 $. Potwierdzone: 3 wady D6 (#7–#9) i 1 drobna (#10), 4 nowe odesłania D3 (#39–#42, w tym
1 drobne). Precyzja ok. 11 % (8 z 70), niższa niż w pierwszej fali, bo kodeksy proceduralne i Ordynacja mają
dużo wyczerpanych przepisów przejściowych i przepisów szczególnych, które model bierze za kolizje. Wszystkie
potwierdzone pozycje to odesłania po nowelizacjach (przeniesienie treści, przenumerowanie). Trzy z nich
(KKS 51 § 4, KSH 594, Kodeks wyborczy 195 lit. b) to odesłania martwe od pierwszego dnia: nowelizacja w jednym
artykule przenosi treść, a w drugim przepisuje stary numer.

## Trzecia fala: CIT, PIT, VAT (2026-12-11)

Te same ustawienia, 2,73 mln znaków, 0,18 $. 27 wskazań (CIT 8, PIT 12, VAT 7).

### D6 #11. Ustawa o VAT art. 15a ust. 13: do nowej umowy o grupę VAT stosuje się „ust. 7” (zakaz członkostwa w dwóch grupach) zamiast ust. 10 (treść umowy); błąd od uchwalenia, naprawa od 1.01.2027

- **Przepis** (art. 15a dodany ustawą z 29.10.2021, DU/2021/2105, Polski Ład): „W celu przedłużenia okresu
  funkcjonowania grupy VAT przedstawiciel grupy VAT składa […] nową umowę […]. Do nowej umowy przepis ust. 7
  stosuje się odpowiednio.”
- **Co jest pod adresem:** ust. 7: „Podmiot może być członkiem tylko jednej grupy VAT.” Wymogi umowy (forma
  pisemna, nazwa „GV”, dane członków, przedstawiciel, okres co najmniej 3 lat) są w ust. 10. Numeracja w ustawie
  z 2021 r. była taka sama jak dziś (sprawdzone w DU/2021/2105), więc odesłanie było błędne od początku.
- **Stan dziś:** ustawa z 4.09.2026 (DU/2026/1270, art. 1 pkt 5) zastępuje „ust. 7” wyrazami „ust. 10”
  od 1.01.2027; tekst ujednolicony pokazuje „[ust. 7] <ust. 10>”. Wada trwała 5 lat i jest naprawiona
  w uchwalonej ustawie; ujmujemy ją jak D3 #40 (KSH 594), jako potwierdzenie, że detektor trafia w wady, które
  ustawodawca sam uznał.

### Pozostałe pozycje trzeciej fali

- **Odrzucone: przepisy przejściowe, epizodyczne i wyczerpane.** CIT art. 38n i 38na (warunki PGK w latach
  COVID 2020–2021, cel art. 1a ust. 2 pkt 4 uchylony później), art. 42 (wejście w życie 1992); PIT art. 52o
  (zaliczki z marca i kwietnia 2020), 52j (ulga za 2018 r.), 54 ust. 6 i 58 (przepisy końcowe z 1991 r.);
  VAT art. 146k (lata 2022–2023), 152, 153, 154, 159 (przejście z 2004 r.).
- **Odrzucone: zakresy obejmujące uchyloną jednostkę** (CIT art. 1a ust. 2 pkt 3 „pkt 1 lit. a–c”, art. 16p
  ust. 2 „3e–4a”). Sens zakresu się nie zmienia, przyjęta technika.
- **Odrzucone: zmiana już w tekście** (VAT art. 106b ust. 3 pkt 2 „[art. 117 pkt 1] <art. 117 ust. 1 pkt 1>”:
  odesłanie zmienia się razem z celem).
- **Odrzucone jako celowe konstrukcje lub poprawne odesłania:** CIT art. 18d ust. 3d–3e vs 7, 16 ust. 1 pkt 49a
  vs ust. 5e, 26 ust. 7 → ust. 1af (ust. 1af mówi o dniu wypłaty odsetek), 4a pkt 10 vs 19 vs 25 ust. 1g; PIT
  art. 30f vs 23m (definicje dla różnych rozdziałów), 22k ust. 7 vs 14, 22d vs 14, 30g ust. 4 vs 17, 45c vs 52v,
  23 ust. 1 pkt 47 vs 47a, 21 ust. 43 vs 30j, 44 ust. 7c pkt 2 („mały przedsiębiorca w rozumieniu przepisów
  o działalności gospodarczej”: odesłanie ogólne, dziś trafia w art. 7 Prawa przedsiębiorców).

## Czwarta fala: 18 dużych ustaw administracyjnych i gospodarczych (2026-12-11)

Uruchomione 18 ustaw (OZE, cudzoziemcy, Prawo lotnicze, Prawo energetyczne, obrona Ojczyzny, Prawo wodne,
świadczenia z NFZ, POŚ, Prawo bankowe, PoRD, Prawo farmaceutyczne, PZP, Prawo oświatowe, PSWiN, Policja, akcyza,
rynek pracy, obrót instrumentami finansowymi), Savant 1.4, reasoning high. Wszystkie 18 ustaw
przeczytane (207 wskazań). Pierwsze 12 ustaw (136 wskazań): Prawo energetyczne, OZE, cudzoziemcy, obrona Ojczyzny, Prawo lotnicze (bieg powtórzony po zerwanym
strumieniu), Prawo bankowe, POŚ, świadczenia z NFZ, Prawo oświatowe, PZP, Prawo wodne, PSWiN.

### D6 #12. Prawo energetyczne art. 11zn ust. 13: wykreślenie z urzędu „z przyczyn, o których mowa w ust. 11 pkt 2 i 3” (przyczyny odmowy wpisu) zamiast ust. 12 pkt 2 i 3

- **Przepis** (art. 11zn dodany ustawą DU/2023/1681, art. 1 pkt 41, w życiu po 12 miesiącach od ogłoszenia):
  „Wykreślenie z wykazu obywatelskich społeczności energetycznych z przyczyn, o których mowa w ust. 11 pkt 2 i 3,
  następuje z urzędu.”
- **Co jest pod adresem:** ust. 11 to katalog przyczyn **odmowy wpisu** (pkt 2: wniosek niezgodny ze stanem
  faktycznym, pkt 3: statut niezgodny z celem). Przyczyny **wykreślenia** są w ust. 12: pkt 1 na wniosek
  społeczności, pkt 2 wykreślenie z KRS, pkt 3 prawomocny zakaz działalności. Z urzędu może następować tylko
  wykreślenie z pkt 2 i 3 ust. 12.
- **Wzorzec w tej samej ustawie:** art. 5b4 o wykazie agregatorów ma tę samą budowę: ust. 7 wylicza przyczyny
  wykreślenia (pkt 1–3 z urzędu, pkt 4 na wniosek), a ust. 8 poprawnie odsyła do „ust. 7 pkt 1–3”.
- **Skutek:** przepis daje Prezesowi URE podstawę do wykreślenia z urzędu z przyczyn, których ust. 12 nie zna,
  a dla przyczyn z ust. 12 pkt 2–3 nie mówi, że działają z urzędu. Brzmienie identyczne w DU/2023/1681, więc to
  błąd ustawy, nie tekstu ujednoliconego.

### D6 #13. (drobne) Prawo energetyczne art. 7 ust. 8e1 pkt 3: dwa razy „art. 8d11 pkt 3” zamiast „ust. 8d11 pkt 3”

- **Przepis** (pkt 3 dodany ustawą DU/2022/2687, w życiu od 21.12.2022): ekspertyza dla „urządzeń, instalacji lub
  sieci innych niż obiekty energetyki jądrowej o których mowa w art. 8d11 pkt 3 […] z obiektów, o których mowa
  w art. 8d11 pkt 3”.
- **Co jest pod adresem:** w ustawie nie ma art. 8d11. Jest art. 7 ust. 8d11, którego pkt 3 dotyczy jednostek
  jądrowych w miejsce bloków węglowych. Brzmienie identyczne w DU/2022/2687. Treść da się odtworzyć, ale to
  odesłanie do jednostki, która nigdy nie istniała.

### D6 #14. Ustawa o OZE art. 160n ust. 10: decyzja środowiskowa „w trybie ustawy z dnia 8 października 2008 r. o udostępnianiu informacji o środowisku…”, a ta ustawa jest z 3 października 2008 r.

- **Przepis** (art. 160n dodany ustawą z 9.10.2025, DU/2025/1535, art. 8; w życiu od 27.11.2025): w przypadku
  sprzeciwu RDOŚ (ust. 9 pkt 2) „Wydanie decyzji o środowiskowych uwarunkowaniach następuje w trybie ustawy
  z dnia 8 października 2008 r. o udostępnianiu informacji o środowisku […]”.
- **Fakt:** ustawa ma datę 3 października 2008 r. (DU/2008/1227, sprawdzone w ELI). Ta sama ustawa nowelizująca
  pięć razy podaje datę poprawnie, w tym w swoim art. 6, który zmienia właśnie tę ustawę; art. 160n ust. 1
  w tekście ujednoliconym też ma datę poprawną. Jedyne wystąpienie „8 października 2008” jest w ust. 10.
- **Skutek:** tytuł pozwala zidentyfikować akt, więc wykładnia nie ma problemu, ale to błąd w tekście ustawy
  z ostatniego roku, w przepisie wprowadzającym nowy tryb dla OZE w obszarach przyspieszonego rozwoju.

### D6 #15. Ustawa o OZE art. 2 pkt 40: „zboża pełnowartościowe” określone w „art. 7 rozporządzenia wymienionego w pkt 3”, a pkt 3 od 14.07.2018 nie wymienia żadnego rozporządzenia

- **Przepis** (od uchwalenia, DU/2015/478): „zboża pełnowartościowe – ziarna zbóż spełniające wymagania
  jakościowe dla zbóż w zakupie interwencyjnym określone w art. 7 rozporządzenia wymienionego w pkt 3”.
- **Historia:** w brzmieniu pierwotnym definicja biomasy (pkt 3) wymieniała rozporządzenie Komisji (WE)
  nr 1272/2009 (zakup interwencyjny). Ustawa DU/2018/1276 (w życiu od 14.07.2018) nadała pkt 3 nowe brzmienie
  bez tego rozporządzenia; ustawa DU/2026/1347 (2026) zmieniła pkt 3 ponownie, też bez niego. Pkt 40 nie
  zmieniono.
- **Skutek:** definicja odsyła do aktu, którego ustawa już nie wymienia; pojęcie jest używane m.in. w art. 73
  ust. 2 pkt 1 lit. a (warunek udziału w aukcji: nie wykorzystano zbóż pełnowartościowych). Identyfikację
  rozporządzenia trzeba odtwarzać z brzmienia historycznego. Samo rozporządzenie nr 1272/2009 uchyliło
  rozporządzenie delegowane Komisji (UE) 2016/1238 (Dz. Urz. UE L 206 z 30.07.2016; stosowane od 1.10.2016, część
  o zakupie interwencyjnym od 1.07.2017). Odesłanie jest więc puste podwójnie: ustawa nie wskazuje aktu, a akt,
  który wskazywała, nie obowiązuje.

### D6 #16. Ustawa o obronie Ojczyzny art. 472 ust. 11: „funduszu na zapomogi dla byłych żołnierzy […], o którym mowa w ust. 8”, a ten fundusz tworzy ust. 7

- **Przepis** (od uchwalenia, DU/2022/655): „Środki finansowe funduszu na zapomogi dla byłych żołnierzy innych niż
  żołnierze zawodowi, o którym mowa w ust. 8, pozostają w dyspozycji Ministra Obrony Narodowej.”
- **Co jest pod adresem:** ust. 7 tworzy „Fundusz na nagrody i zapomogi dla byłych żołnierzy innych niż żołnierze
  zawodowi” (co najmniej 5 % funduszu z ust. 6). Ust. 8 dotyczy wyodrębnienia środków w funduszu dla **czynnych**
  żołnierzy innych niż zawodowi (ust. 5 pkt 1), dla dowódców i MON. Brzmienie identyczne w ustawie pierwotnej.
- **Skutek:** wskazana jednostka nie tworzy funduszu dla byłych żołnierzy, więc ust. 11 dosłownie nie ma do
  czego się odnieść; zamierzone było ust. 7.

### D6 #17. (drobne) Ustawa o OZE art. 4 ust. 2 pkt 3 lit. b: „prosumenta wirtualnego energii elektrycznej”, a ustawa definiuje „prosumenta wirtualnego energii odnawialnej”

- Definicja w art. 2 pkt 27b; wszędzie indziej (także w lit. a tego samego punktu) użyto terminu
  zdefiniowanego. Wariant „energii elektrycznej” wprowadziła ustawa DU/2021/2376 (od 1.04.2022) i powtórzyła
  przy nowym brzmieniu lit. b ustawa DU/2025/759 (od 11.06.2025). Niekonsekwencja terminologiczna, treść jasna.

### D6 #18. Prawo lotnicze art. 205b ust. 6 pkt 2 i art. 96 ust. 5a: „rozporządzenia nr 261/2006/WE” i „rozporządzenia nr 1178/2001/UE”; ustawa posługuje się rozporządzeniami 261/2004/WE i 1178/2011/UE

- Oba przepisy pochodzą z tej samej nowelizacji z 14.12.2018 (DU/2019/235, w życiu od 1.04.2019), brzmienie
  identyczne w Dzienniku Ustaw.
- **art. 205b ust. 6 pkt 2:** po nadzorze Prezes ULC poucza o art. 209uf „w przypadku naruszenia przepisów
  rozporządzenia nr 261/2006/WE lub rozporządzenia nr 2111/2005/WE”. Prawa pasażerów (odszkodowania za odwołane
  i opóźnione loty) reguluje rozporządzenie nr 261/2004/WE, które ustawa wymienia w art. 205a i 205b ust. 1.
  Rozporządzenia „261/2006/WE” ustawa nie zna.
- **art. 96 ust. 5a:** uznawanie licencji z państw EOG „w zakresie nieobjętym przepisami rozporządzenia nr
  1178/2001/UE”. Licencje personelu lotniczego reguluje rozporządzenie Komisji (UE) nr 1178/2011, tak wymienione
  w art. 95g, 108 i innych. Rozporządzenia 1178/2001 w ustawie nie ma.
- **Skutek:** dwie literówki w numerach aktów UE; treść da się odtworzyć z kontekstu, ale przepis o pouczeniu
  w postępowaniu nadzorczym wskazuje akt, którego ustawa nie wprowadza.

### D6 #19. (drobne) Prawo lotnicze art. 205a: ten sam organ to raz „Rzecznik Praw Pasażerów”, raz „Rzecznik Praw Pasażera”

- Ust. 1, 2 i 16 pkt 1 mówią o „Rzeczniku Praw Pasażerów”, ust. 3–7 i 12–17 oraz art. 205b ust. 2 o „Rzeczniku
  Praw Pasażera”. Obie formy pochodzą z DU/2019/235 (także jej art. 11). Niekonsekwencja nazwy organu.

### D6 #20. Prawo lotnicze art. 171c: obowiązek zgłaszania „zmian danych, o których mowa w art. 166 ust. 2”, a od 1.04.2019 art. 166 ust. 2 nie zawiera żadnych danych

- **Przepis** (dodany 30.04.2018 ustawą wprowadzającą Prawo przedsiębiorców, DU/2018/650, art. 79 pkt 11):
  przewoźnik lotniczy zgłasza Prezesowi Urzędu „wszelkie zmiany danych, o których mowa w art. 166 ust. 2,
  w terminie 14 dni od ich powstania”.
- **Cel wtedy:** art. 166 ust. 2 wyliczał treść wniosku o koncesję: oznaczenie przedsiębiorcy i siedziby, numer
  KRS i NIP (zmieniony tą samą ustawą DU/2018/650), zakres działalności.
- **Cel dziś:** DU/2019/235 (art. 1 pkt 109) nadała art. 166 nowe brzmienie: ust. 2 „Wzór wniosku o udzielenie
  koncesji określają przepisy wydane na podstawie art. 172.” Art. 171c nie zmieniono.
- **Skutek:** obowiązek informacyjny, którego naruszenie może skutkować sankcjami koncesyjnymi, wskazuje dziś
  przepis o wzorze wniosku, a nie katalog danych. Zakres obowiązku trzeba odtwarzać z rozporządzenia.

### D6 #21. Prawo ochrony środowiska art. 315 ust. 3: „pora dnia i pora nocy” przy karach za hałas to przedziały z art. 112a pkt 2, a od 14.11.2019 art. 112a pkt 2 definiuje „główną drogę”

- **Przepis** (brzmienie od 28.07.2005, DU/2005/954): kary za przekroczenie dopuszczalnego poziomu hałasu wymierza
  się odrębnie dla pory dnia i pory nocy (ust. 1); „Przez porę dnia i porę nocy rozumie się odpowiednie przedziały
  czasu, o których mowa w art. 112a pkt 2.”
- **Cel wtedy:** art. 112a pkt 2 definiował wskaźniki LAeq D (pora dnia 6–22) i LAeq N (pora nocy 22–6).
- **Cel dziś:** ustawa z 30.08.2019 (DU/2019/2087, w życiu od 14.11.2019) nadała art. 112a nowe brzmienie;
  wskaźniki LAeq D i LAeq N są w pkt 1 lit. b, a pkt 2 brzmi: „głównej drodze – rozumie się przez to drogę, po której
  przejeżdża rocznie więcej niż 3 miliony pojazdów”. Art. 315 nie zmieniono.
- **Skutek:** przepis o wymiarze kar pieniężnych za hałas definiuje porę dnia i nocy przez odesłanie do definicji
  drogi. Wymiar kary da się ustalić tylko wykładnią historyczną (przedziały z pkt 1 lit. b). Przepis sankcyjny
  powinien być jednoznaczny.

### D6 #22. Prawo oświatowe art. 101 ust. 3: wicedyrektor przedszkola „w innych przypadkach niż określone w ust. 1”, a przypadki wylicza ust. 2

- Ust. 1: „Podstawową jednostką organizacyjną przedszkola jest oddział.” Ust. 2: wicedyrektora można utworzyć
  w przedszkolu liczącym co najmniej 6 oddziałów, z oddziałami w różnych miejscach albo z 2 oddziałami pracującymi
  ponad 10 godzin. Ust. 3 pozwala dyrektorowi za zgodą organu prowadzącego utworzyć stanowisko „w innych przypadkach
  niż określone w ust. 1”. Brzmienie od uchwalenia ustawy (DU/2017/59), zamierzone było ust. 2.

### D6 #23. (drobne) Prawo ochrony środowiska art. 421l: „Ekologiczny Fundusz Poręczeń i Gwarancji” (ust. 1) i „Ekologiczny Fundusz Gwarancji i Poręczeń” (ust. 4a)

- Ta sama instytucja w BGK pod dwiema nazwami w jednym artykule. Pochodzenia ust. 4a nie ustalaliśmy.

### D6 #24. Prawo o szkolnictwie wyższym i nauce art. 45 ust. 4 pkt 4: przy likwidacji uczelni niepublicznej „przepis art. 36 ust. 11 stosuje się odpowiednio” (kontynuacja kształcenia) zamiast ust. 12 (niezakończone przewody o stopnie)

- **Przepis** (od uchwalenia, DU/2018/1668, w życiu od 1.10.2018): z dniem postawienia uczelni niepublicznej w stan
  likwidacji „4) uczelnia nie nadaje stopni naukowych i stopni w zakresie sztuki; przepis art. 36 ust. 11 stosuje
  się odpowiednio”.
- **Co jest pod adresem:** art. 36 (likwidacja uczelni publicznej) ust. 11: „Likwidator zapewnia studentom oraz
  doktorantom możliwość kontynuowania kształcenia; przepisy art. 82 i art. 206 stosuje się odpowiednio.” Tę samą
  regułę art. 45 ma już w ust. 2. Przepisem o stopniach jest ust. 12: „Postępowania w sprawie nadania stopnia
  naukowego lub stopnia w zakresie sztuki, wszczęte i niezakończone do dnia postawienia uczelni w stan likwidacji,
  prowadzą podmioty wskazane przez RDN.” Numeracja art. 36 jest taka sama od uchwalenia (sprawdzone w DU/2018/1668).
- **Skutek:** dla uczelni niepublicznej ustawa nie wskazuje, kto dokończy wszczęte postępowania o nadanie stopnia;
  odpowiednie stosowanie ust. 12 trzeba wywodzić z celu przepisu, wbrew jego literze.

### Błąd tekstu ujednoliconego: Prawo wodne art. 272 ust. 16d

- W tekście ujednoliconym Kancelarii Sejmu (stan 2026-10-28) ust. 16d zaczyna się od „Błąd! Nie zdefiniowano
  zakładki.)”, czyli pozostałości pola edytora. Ustawa nowelizująca (DU/2023/1963, art. 1 pkt 17 lit. g) ma
  poprawne brzmienie „16d. Deklaracja, o której mowa w ust. 16c, zawiera: […]”. Wada tylko tekstu informacyjnego
  ISAP, nie ustawy; nie liczymy jej do D6.

### Nowe odesłania D3 z czwartej fali

D3 #43 (Prawo energetyczne art. 52 ust. 2 pkt 3 → art. 9e i 9o), #44 (obrona Ojczyzny art. 232 ust. 1 →
art. 228 ust. 1 pkt 6), #45 (OZE art. 47 ust. 9 → ust. 8 pkt 3), #46 (Prawo oświatowe art. 122 ust. 8 pkt 2 →
ust. 3 pkt 1), #47 (Prawo bankowe art. 10 ust. 2 → art. 9d ust. 2), #48 (NFZ art. 106 ust. 10 pkt 5 → art. 21), #49 (PoRD art. 131 ust. 2 pkt 2 → art. 130 ust. 1),
#50 (farmaceutyczne art. 78 ust. 1 pkt 8 → pkt 6), #51 (farmaceutyczne art. 116 ust. 2 → art. 65 ust. 8); opisy
w `d3_findings.md`.

### Odrzucone (pierwsze 4 ustawy)

- **Przepisy przejściowe i wyczerpane:** Prawo energetyczne art. 62e (termin do 31.12.2021), art. 72 (wejście
  w życie art. 18 ust. 3–4 w 1999 r.); cudzoziemcy art. 520 pkt 1 (art. 139, 146 i 150 ust. 1), art. 522;
  OZE art. 209, 212–216, 218 (pierwsze sprawozdania i utworzenie spółki).
- **Lex specialis lub celowe rozróżnienie:** cudzoziemcy art. 403 ust. 3 vs 3a (przedłużenie pobytu w ośrodku),
  405 ust. 1 vs 2 (wniosek przed upływem 3. miesiąca ciąży, by przenieść przed 4.), 65 ust. 1f vs 74a (wizy
  studenckie), 398 ust. 6 vs 401 ust. 6 (zażalenie na postanowienie organu albo sądu), 121 ust. 1 vs 4;
  OZE art. 70f ust. 1 vs 3 (wyjątek dla biogazu i hydroenergii), art. 163 ust. 1 vs 3, art. 184o, 77 ust. 5;
  obrona Ojczyzny art. 386 ust. 3 (krąg rzeczników), 200 ust. 1a vs 450, 95 ust. 8 vs 228 ust. 1 pkt 7, 186.
- **Odesłania poprawne lub dopuszczalne:** Prawo energetyczne art. 56 ust. 1 pkt 5b (informacje „z pkt 1 lit.
  a–c” identyfikują treść), 11t ust. 5 (wyliczenie z uchylonym ust. 3, drobne), zakresy z uchyloną jednostką
  (cudzoziemcy art. 60 ust. 2 pkt 3 „18a–21”, obrona Ojczyzny art. 105 ust. 5 „6–10”).
- **Odrzucone po doczytaniu:** Prawo energetyczne art. 47 ust. 2f (ciepło z termicznego przekształcania odpadów
  wyceniane jak z instalacji OZE, art. 23 ust. 2 pkt 18 lit. c tiret czwarte: wybór ustawodawcy, nie błąd odesłania);
  bankowe art. 6db odrzucone (art. 6a ust. 3 wylicza czynności, których
  ust. 1 art. 6db pozwala powierzyć; odesłania spójne).


### Odrzucone (kolejne 6 ustaw)

- **Odesłanie poprawne w technice prawodawczej:** PZP art. 619 ust. 2 pkt 6 „ust. 1 pkt 1 lub pkt 1–5”: ustawa
  DU/2020/2275 celowo zastąpiła „ust. 2 pkt 1–5” wyrazami „pkt 1–5”, bo to punkty tego samego ustępu.
- **Lex specialis, celowe rozróżnienia, polityka:** Prawo lotnicze art. 209m (kara „nie więcej niż 2 % obrotu,
  nie mniej niż 25 000 zł”: wada konstrukcji kary, ale nie sprzeczność tekstu; do ewentualnego opisu osobno),
  87⁶, 44 ust. 3, 53a vs 53c, 197 ust. 8; bankowe art. 4a vs 141a (terminy skarg), 59a vs 60, 62a ust. 4, 141f vs
  141l, 9ca; POŚ art. 193, 281 vs 315b (lex specialis terminów), 277 vs 315b, 352 vs 245, 18c ust. 1 pkt 2–3,
  401c ust. 9a pkt 4 (przeznaczenie środków, wybór ustawodawcy); NFZ art. 67 ust. 4 vs 5, 86 ust. 2b, 18 ust. 2;
  oświatowe art. 121a ust. 11–12, 68 ust. 3–3a, 26b ust. 17, 122 ust. 5–6; PZP art. 111.
- **Przepisy przejściowe i końcowe:** NFZ art. 252 pkt 1; bankowe art. 183 ust. 1.
- **Odrzucone po doczytaniu (Prawo lotnicze):** art. 209d („wbrew art. 88 ust. 3”: ust. 3 wylicza urządzenia
  podlegające wpisowi, odesłanie trafne); art. 209w ust. 2 („kary, o których mowa w art. 209a ust. 2”: ust. 2 odsyła
  do załącznika nr 1 z wysokością kar za poszczególne naruszenia, odesłanie do obronienia).
- **Artefakt PDF:** bankowe numeracja art. 1 (dwa „pkt 1”: odnośnik i przepis). Art. 6db rozstrzygnięty niżej.

### Odrzucone (Prawo wodne, PSWiN)

- Prawo wodne: art. 104 ust. 2 vs 105 ust. 2 (dawka azotu: wyjątek), 51 ust. 3 vs 331 ust. 6 (różne przekazania),
  274 pkt 5 lit. c (progi retencji czytane rozłącznie), 299 ust. 3 vs 5, 176 ust. 8 (odsyła do ust. 10 i 11 łącznie),
  39 ust. 15 i 40 ust. 3 pkt 1 („sprzeciwu, o którym mowa w ust. 13” opisuje sprzeciw, nie termin), 240, 335, 467
  („system informacyjny gospodarki wodnej”, drobne, nie sprawdzane).
- PSWiN: art. 284 ust. 3 vs 300 (lex specialis dla upomnienia), 396–399 (plan 3 lata, finansowanie 4), 149–150a,
  343a i 344 ust. 3–4 (dostęp a udostępnianie: różne pojęcia).

### D6 #25. Ustawa o Policji art. 25 ust. 21b (wejdzie w życie 19.05.2028): „art. 13c pkt 3” zamiast ust. 13c pkt 3

- **Przepis** (dodany ustawą z 23.01.2026 o zawodzie psychologa, DU/2026/187; w życiu od 19.05.2028): do badań
  psychologicznych „o których mowa w ust. 2 pkt 4, ust. 5 pkt 2, ust. 12 pkt 1 lit. b, ust. 12a pkt 2, ust. 12c pkt 1
  lit. c oraz art. 13c pkt 3” nie stosuje się przepisów ustawy o zawodzie psychologa.
- **Co jest pod adresem:** w ustawie o Policji nie ma art. 13c. Jest art. 25 ust. 13c (postępowanie kwalifikacyjne
  byłego policjanta do służby kontrterrorystycznej), którego pkt 3 to „badania psychologicznego, w tym testu
  psychologicznego”. Brzmienie identyczne w DU/2026/187.
- **Skutek:** wyłączenie dla jednej ścieżki naboru wskazuje nieistniejący artykuł. Jak D6 #2 i #3, to wada
  w przepisie, który jeszcze nie wszedł w życie: można ją poprawić przed 2028 r.

### D6 #26. (drobne) Ustawa o obrocie instrumentami finansowymi art. 110ed ust. 2: „rozporządzenia 575/213” zamiast 575/2013 (CRR)

- Dodane ustawą DU/2023/825 (w życiu od 1.10.2023); w całej ustawie skrót to „rozporządzenie 575/2013”. Ta sama
  literówka była już wcześniej w art. 162 ust. 1 (DU/2015/1844, od 1.01.2016) i stamtąd zniknęła; w tekście
  ujednoliconym z 2026 r. zostało jedno wystąpienie.

### D6 #27. (drobne) Ustawa o rynku pracy art. 55 ust. 7 pkt 1: osoba niepełnosprawna dołącza „oprócz dokumentów, o których mowa w ust. 1”, a dokumenty wylicza ust. 5

- Ustawa z 20.03.2025 (DU/2025/620, w życiu od 1.06.2025), brzmienie od uchwalenia. Ust. 1: „Rejestracja
  bezrobotnych albo poszukujących pracy następuje na wniosek.” Odwzorowania cyfrowe świadectw, dyplomów i świadectw
  pracy przy rejestracji elektronicznej (ust. 2 pkt 1) wylicza ust. 5. Zamierzone było ust. 5.

### D6 #28. (drobne) PoRD art. 86 ust. 1: pojazdy służb wyłączone z „wymogu posiadania zezwolenia starosty, o którym mowa w art. 83 ust. 1 pkt 1 lit. b”, a od 22.09.2009 lit. b nie przewiduje żadnego zezwolenia

- Odesłanie było trafne w brzmieniu z DU/2004/1808 (od 21.08.2004): art. 83 ust. 1 pkt 1 lit. b dopuszczał
  badania w podstawowej stacji, „jeżeli stacja posiadała zezwolenie starosty […] wydane przed dniem wejścia
  w życie ustawy — Przepisy wprowadzające ustawę o swobodzie działalności gospodarczej”.
- DU/2009/802 art. 1 pkt 11 nadał art. 83 ust. 1 nowe brzmienie (w życiu po 90 dniach od ogłoszenia, ok. 22.09.2009).
  Od tej chwili lit. b to „dodatkowe badania techniczne”, bez zezwolenia. Od 1.06.2024 (DU/2023/1720) lit. b dotyczy
  ciągników rolniczych.
- Ustawodawca nadawał art. 86 ust. 1 nowe brzmienie jeszcze trzy razy i za każdym razem przepisywał martwe
  wyłączenie: DU/2009/1323 (od 31.10.2009, miesiąc po zmianie art. 83), DU/2012/1448, DU/2016/1948.
- Skutek praktyczny żaden (wyłączenie z wymogu, którego nie ma). Wartość dowodowa: odesłanie do treści przepisu,
  a nie tylko do numeru, przetrwało cztery nowelizacje.

### D6 #29. (drobne) Ustawa o świadczeniach (NFZ) art. 97 ust. 3 pkt 10: Fundusz wylicza „kwoty, o których mowa […] w art. 102 ust. 5 pkt 29”, a pkt 29 od uchwalenia nie zawiera żadnych kwot

- Oba przepisy dodała ta sama ustawa refundacyjna (DU/2011/696, w życiu od 1.01.2012), art. 63 pkt 25 lit. b
  i pkt 26. Pkt 29 w jej brzmieniu i do dziś: „gromadzenie i przetwarzanie informacji dotyczących umów, o których
  mowa w art. 41 ustawy o refundacji”. Kwoty pojawiają się w pkt 26 (zestawienia kwot z art. 4 i 34 ustawy
  o refundacji, czyli tych samych, które pkt 10 wymienia osobno) i w pkt 27 (kwota refundacji).
- Zamierzonej jednostki nie ustaliliśmy; błąd jest od uchwalenia, nie skutkiem późniejszej nowelizacji. Brzmienie
  sprawdzone w tekstach jednolitych z 2015, 2019 i 2022 r. (DU/2015/581, DU/2019/1373, DU/2022/2561).

### D6 #30. Prawo farmaceutyczne art. 106 ust. 1: zezwolenie na aptekę szpitalną wymaga „kierownika apteki spełniającego wymogi określone w art. 88 ust. 2”, a od 16.04.2021 art. 88 ust. 2 to wymogi dla kierownika apteki ogólnodostępnej, które art. 93 celowo zastąpił własnymi

- Do 15.04.2021 art. 88 ust. 2 był ogólny („Kierownikiem apteki może być farmaceuta […], który ma co najmniej
  5-letni staż pracy w aptece lub 3-letni […] ze specjalizacją z zakresu farmacji aptecznej”), a art. 93 ust. 2
  stosował do kierownika apteki szpitalnej i zakładowej „art. 88 ust. 2–5”. Art. 106 ust. 1 był z tym spójny
  (sprawdzone w obwieszczeniu DU/2020/944).
- Ustawa o zawodzie farmaceuty (DU/2021/97, art. 83 pkt 5 i 7, w życiu od 16.04.2021) nadała art. 88 ust. 2
  brzmienie „Kierownikiem apteki ogólnodostępnej może być farmaceuta, który […] posiada tytuł specjalisty […] oraz
  co najmniej dwuletni staż pracy w aptece ogólnodostępnej”. W art. 93 ust. 2 zawęziła odesłanie do „art. 88
  ust. 2b–2f, 4 i 5” i dodała ust. 3 z odrębnymi warunkami dla kierownika apteki szpitalnej (m.in. dwuletnie
  doświadczenie w aptece szpitalnej lub zakładowej). Art. 106 ust. 1 został bez zmian.
- Skutek dosłowny: farmaceuta spełniający art. 93 ust. 3, ale bez stażu w aptece ogólnodostępnej, może być
  kierownikiem apteki szpitalnej, a jednocześnie jego zatrudnienie nie spełnia warunku zezwolenia z art. 106 ust. 1.
  Zamierzone było zapewne „art. 93 ust. 3”. Przepis przejściowy (art. 93 ust. 2 i 3 DU/2021/97) chroni tylko
  osoby pełniące już funkcję.

### Błąd urzędowego tekstu jednolitego: Prawo farmaceutyczne art. 31 ust. 1a („decyzji ministra”)

- DU/2007/492 dodała ust. 1a z dwoma zdaniami o ministrze: „Minister właściwy do spraw zdrowia może określić
  w decyzji […]” i „Termin określony w decyzji ministra właściwego do spraw zdrowia nie może być dłuższy niż
  6 miesięcy”.
- DU/2011/451 art. 1 pkt 3: „w art. 31 ust. 1 i 1a […] użyte w różnym przypadku wyrazy »minister właściwy do spraw
  zdrowia« zastępuje się użytymi w odpowiednim przypadku wyrazami »Prezes Urzędu«”. Obejmuje to oba zdania.
- Obwieszczenia tekstu jednolitego (sprawdzone: DU/2016/2142, DU/2025/750, DU/2026/612) i tekst Kancelarii Sejmu
  zmieniły tylko zdanie pierwsze; w drugim nadal jest „decyzji ministra właściwego do spraw zdrowia”. Wada
  tekstu jednolitego, nie ustawy; nie liczymy do D6.

### D6 #31. Ustawa o OZE, załącznik część I.2: sposób obliczania ograniczenia emisji dla paliw z biomasy odsyła do części II.3 (metodyka), II.4 i II.5, a w tym załączniku metodyka to część II.2, a części II.5 nie ma

- Załącznik dodała DU/2025/303 (załącznik nr 3, w życiu od 1.04.2025). Układ: II.1 wartości typowe i standardowe,
  II.2 METODYKA (pkt 1 wzór na E, pkt 7 emisje el ze zmiany użytkowania gruntów), II.3 szczegółowe wartości emisji,
  II.4 całkowite wartości typowe i standardowe.
- Część I.2 odsyła do „metodyki określonej w części II.3. w pkt 7”, „wzoru, o którym mowa w części II.3. w pkt 1”,
  „metod określonych w części II.3.” i „szczegółowych wartości standardowych określonych w części II.4. lub II.5.”.
- Ta sama ustawa nadała nowy załącznik ustawie o biokomponentach i biopaliwach ciekłych. Tam część I.2 ma
  identyczny tekst i jest poprawna, bo tamten załącznik ma części II.1–II.5 z metodyką w II.3. Część I.2 załącznika
  OZE skopiowano bez przenumerowania; wada od ogłoszenia (sprawdzone w DU/2025/303). Zamierzone: II.2 zamiast II.3
  oraz zapewne II.3 (i II.4) zamiast „II.4. lub II.5.”.

### D6 #32. (drobne) Prawo energetyczne art. 5ac ust. 6 pkt 5: „umowy sprzedaży rezerwowej […], o których mowa w ust. 2”, a ust. 2 to wyłączenie odpowiedzialności operatora; umowę reguluje ust. 3

- Brzmienie od ustawy DU/2023/1681 (w życiu od 7.09.2023), która dodała cały art. 5ac. Ust. 2: „Operator informacji
  rynku energii nie ponosi odpowiedzialności […]”. Ust. 3: sprzedawca rezerwowy „staje się z mocy prawa stroną umowy
  sprzedaży rezerwowej energii elektrycznej lub umowy kompleksowej zawierającej postanowienia umowy sprzedaży
  rezerwowej”. Zamierzone było ust. 3.

### D6 #33. (drobne) Prawo energetyczne art. 45a ust. 1: ceny w umowie z ceną dynamiczną „publikowanych przez podmiot, o którym mowa w art. 5 ust. 4f”, a ust. 4f nie wskazuje żadnego podmiotu; ceny publikuje giełda z ust. 4i

- Oba przepisy w obecnym brzmieniu nadała ta sama ustawa DU/2023/1681 (od 7.09.2023). Art. 5 ust. 4f: „sprzedaż energii
  elektrycznej może odbywać się na podstawie umowy z ceną dynamiczną”. Ust. 4i: spółka prowadząca giełdę towarową
  „zamieszcza na swoich stronach internetowych informacje na temat cen […] na rynku dnia następnego i dnia
  bieżącego”. Zamierzone było ust. 4i. Przepis służy do wyliczania opłat dla odbiorcy, więc odesłanie ma znaczenie
  praktyczne, choć intencja jest czytelna.

### D6 #34. (drobne) Prawo farmaceutyczne art. 3 ust. 3: organem wydającym pozwolenie jest „Prezes Urzędu Produktów Leczniczych, Wyrobów Medycznych i Produktów Biobójczych”, bez słowa „Rejestracji”

- Brzmienie nadała DU/2011/451 (art. 25 pkt 2 lit. a w części zmieniającej Prawo farmaceutyczne, od 1.05.2011), czyli
  ta sama ustawa, która tworzy „Urząd Rejestracji Produktów Leczniczych, Wyrobów Medycznych i Produktów
  Biobójczych” i w swoim art. 1 i 2 używa pełnej nazwy. Art. 8 ust. 4 Prawa farmaceutycznego też używa pełnej nazwy.
  Błąd nazwy organu w przepisie, który wprowadza skrót „Prezes Urzędu” dla całej ustawy; urzędowe teksty jednolite
  (DU/2016/2142, DU/2026/612) go powtarzają.

### Drobne, niezaliczone

- Ustawa o OZE art. 73 ust. 2 pkt 2 i art. 83h ust. 3: „w przypadku instalacji […], o której mowa w art. 60a ust. 1”,
  a pięć równoległych przepisów (np. art. 71, 75, 79) pisze „ust. 2”. Wymóg udziału biomasy z ust. 2 ma treść tylko
  dla instalacji z ust. 2, więc to niespójność bez skutku.
- Ustawa o świadczeniach art. 19a ust. 2 pkt 1 lit. c (od 1.01.2026, DU/2025/1537): „listy oczekujących […],
  o której mowa w art. 20 ust. 1a”; ust. 1a tylko wyłącza z listy kontynuujących leczenie, listę prowadzi się według
  ust. 2, a ta sama ustawa nowelizująca gdzie indziej odsyła do niej jako „art. 20 ust. 2”. Literalnie „o której mowa”
  się zgadza; nie liczymy.
- Prawo lotnicze art. 140 ust. 2: do uprawnień Komisji Lotnictwa Państwowego „stosuje się odpowiednio przepisy
  art. 1 ust. 4”. Do 2011 r.: „art. 136 oraz art. 137 ust. 1”. DU/2011/1015 zastąpiła to odesłaniem do art. 1 ust. 4,
  który wylicza przepisy stosowane w lotnictwie państwowym, w tym art. 136 i 137 ust. 1–4. Odesłanie łańcuchowe
  i nieprecyzyjne, ale celowe; nie liczymy.
- PoRD art. 100al ust. 1: „innym podmiotom niż wymienione w art. 100ag–100ak”, a art. 100ag uchyliła DU/2018/957;
  zakres nadal obejmuje art. 100ah–100ak, więc to kosmetyka.
- Prawo farmaceutyczne art. 37ai ust. 1f: „ust. 1b, 1e oraz 1h–1j”, a w art. 37ai po ust. 1i jest ust. 2;
  ust. 1j nie istnieje (zakres kończy się na jednostce, której nie ma).
- Ustawa o obrocie art. 145 ust. 1 pkt 1b (od DU/2015/1513): „art. 141 ust. 1, 2 i 4 oraz ust. 4” – ust. 4
  powtórzony; nie ustaliliśmy, czy chodziło o inną jednostkę.

### Odrzucone (PoRD, farmaceutyczne, Policja, akcyza, rynek pracy, obrót)

- **Przepisy przejściowe i końcowe:** PoRD art. 152; obrót art. 214–221; akcyza art. 163.
- **Lex specialis i stawki przejściowe:** akcyza art. 93, 99, 99b, 99cc vs 165a/165b (stawki na 2026 r.
  w przepisach przejściowych), 46b/46na/46ba, 40 ust. 5 vs 7; PoRD art. 74 ust. 3 vs 3a, 132 vs 132a, 13 ust. 2
  vs 5; Policja art. 6d–6e, 33, 77 vs 89, 5 ust. 5–6, 88 vs 88b, 48, 38 vs 41, 19 ust. 9–9a; rynek pracy art. 141,
  181/183, 146, 368; obrót art. 139, 163, 111.
- **Odesłania poprawne lub zakresy:** rynek pracy art. 201 ust. 2 → art. 28 pkt 1 (katalog form pomocy);
  Policja art. 19 ust. 11 (zakres z uchylonym ust. 4); obrót art. 123d; PoRD art. 100aa ust. 8 (brzmienie
  przyszłe ust. 7).
- **Artefakty tekstu:** Policja art. 77 → art. 75–76 („pominięte” w tekście ujednoliconym).
- **Odrzucone po doczytaniu:** Policja art. 15f pkt 1 („wzory protokołów, o których mowa w art. 15d ust. 9”):
  ust. 9 wymienia prawo do żądania protokołu, a art. 15d–15f dodała naraz jedna ustawa (DU/2018/2399), więc
  odesłanie da się obronić.
- **Odrzucone po doczytaniu:** Policja art. 22 ust. 4 (odszkodowanie „na zasadach i w trybie określonych
  w rozporządzeniu ministra”, bez wyraźnej delegacji): brzmienie z 1990 r., upoważnienie dorozumiane; rozporządzenie
  MSW z 15.10.1991 (DU/1991/437) ELI wciąż oznacza jako obowiązujące. To pytanie o zgodność z art. 92 Konstytucji,
  nie wada odesłania.
- **Odrzucone po doczytaniu:** PoRD art. 140ac ust. 4–5 („kara pieniężna, o której mowa w ust. 2”; ust. 2 mówi
  o wykonaniu ostatecznej decyzji o karze, brzmienie od 2012 r., zrozumiałe); farmaceutyczne art. 51db ust. 2
  („wniosku, o którym mowa w art. 51b ust. 5”; ust. 5 określa treść tego samego wniosku).
- **Odrzucone (akcyza):** art. 99a ust. 4 podaje kwotę 1336,10 zł wprost, nie „dwukrotność”, więc to wybór
  ustawodawcy.

### Podsumowanie czwartej fali

18 ustaw, 207 wskazań, 1,36 $ (z jednym powtórzonym biegiem). Potwierdzone: 23 pozycje D6 (#12–#34, w tym
11 drobnych) i 9 odesłań D3 (#43–#51, w tym 3 drobne), plus 2 błędy tekstu jednolitego (Prawo wodne, Prawo farmaceutyczne art. 31 ust. 1a). 32 pozycje na
207 wskazań, precyzja ok. 15 %. Najczęstszy wzorzec: nowelizacja przepisuje jednostkę (art. 112a POŚ, art. 166
Prawa lotniczego, art. 122 ust. 3 Prawa oświatowego) i nie zmienia odesłań do niej. Drugi: literówki w numerach
aktów UE i dat (OZE 160n, Prawo lotnicze, obrót 575/213).

## Piąta fala: wszystkie ustawy w paczkach po ok. 1 mln znaków (2026-12-11)

Metoda: `tools/d6_bundle.py`. 1168 ustaw z listy obowiązujących (8 bez PDF, ELI zwraca HTTP 500) w 101 paczkach
po maks. 15 aktów i ok. 1 mln znaków. Jedno wywołanie SubQ Savant na paczkę, 10 równolegle. Model oznacza każde
wskazanie identyfikatorem ELI i dosłownymi cytatami. `tools/d6_bundle_collect.py` sprawdza cytaty w tekście
i odsiewa artykuły już oznaczone przez nas (D2/D3) albo przez Nomystrię.

Wynik: 101 paczek, 1133 ustawy, 84,2 mln znaków, 1 h 44 min, 6,50 $ (z nieudanym pierwszym startem). 636 wskazań
(593 z cytatami w tekście). Przeczytane 314 (wszystkie o pewności ≥ 0,75 i część niższych), potwierdzone 45
pozycji (#35–#79), ok. 14 %. Poniżej każda pozycja przeczytana w tekście ujednoliconym i w nowelizacjach.

### D6 #35. Ustawa o Państwowej Inspekcji Sanitarnej art. 37aa ust. 2 pkt 9: w ewidencji laboratoriów badania biegłości „zrealizowane niepóźniej niż w terminie 2 lat od dnia wystąpienia ze zgłoszeniem”, w zgłoszeniu (ust. 3 pkt 9) te same badania „niewcześniej niż w terminie 2 lat przed dniem wystąpienia z tym zgłoszeniem”

- Oba punkty opisują tę samą informację o tym samym laboratorium. Zgłoszenie (ust. 3) wymaga badań z ostatnich
  2 lat przed zgłoszeniem, a ewidencja (ust. 2) dopuszcza badania przeprowadzone do 2 lat po zgłoszeniu. Ewidencja
  powstaje z danych zgłoszenia, więc dosłownie ust. 2 pkt 9 wymaga informacji, których w dniu wpisu jeszcze nie ma.
- Oba brzmienia nadała ta sama nowelizacja DU/2026/605 (od 21.05.2026). Ust. 2 pkt 9 to najpewniej
  przeredagowanie ust. 3 pkt 9 z odwróconym kierunkiem terminu.

### D6 #36. Ustawa o PIS art. 37ab ust. 2: w BIP publikuje się „datę przyjęcia zgłoszenia, o którym mowa w ust. 1 pkt 4”, a art. 37ab ust. 1 pkt 4 to „państwowi graniczni inspektorzy sanitarni” (administratorzy danych); zgłoszenie laboratorium reguluje art. 37aa ust. 1 pkt 4

- Odesłanie wewnętrzne („ust. 1 pkt 4”) przy przepisie skopiowanym z art. 37aa, gdzie ust. 1 pkt 4 to zgłoszenie
  do ewidencji. Ta sama nowelizacja DU/2026/605. Zamiar jest jasny; skutek: przepis o publikacji wskazuje jednostkę,
  która nie mówi o żadnym zgłoszeniu.

### D6 #37. (drobne) Ustawa o rybactwie śródlądowym art. 6e ust. 1: kwalifikacje następcy prawnego „określone w przepisach wydanych na podstawie art. 6d ust. 27”, a upoważnienie do rozporządzenia jest w ust. 26; ust. 27 to wytyczne do tego rozporządzenia

- Brzmienie od 1.01.2018 (DU/2017/1566 art. 481). Przepis przejściowy tej samej ustawy powołuje ust. 26
  poprawnie. Rozporządzenie wydaje się na podstawie ust. 26, więc „przepisów wydanych na podstawie ust. 27” nie ma.

### D6 #38. Ustawa o ochronie granicy państwowej art. 16b ust. 12 pkt 2: do wniosku o rekompensatę dołącza się „dokumenty potwierdzające pozostawanie ubezpieczonych, o których mowa w ust. 6 pkt 1, w ubezpieczeniach emerytalnym i rentowych”, a ust. 6 pkt 1 to rekompensata w wysokości 65 % przychodu; ubezpieczonych wymienia ust. 6 pkt 2 lit. a

- Błąd od pierwotnego brzmienia: art. 16b dodała DU/2023/1114 art. 22 (od 16.06.2023) z tym samym ust. 6
  i tym samym ust. 12 pkt 2. Równoległy ust. 11 pkt 3 odsyła poprawnie do „ust. 6 pkt 2 lit. a”.

### D6 #39. Ustawa o grobach i cmentarzach wojennych art. 6 ust. 4l: wzór umowy o dotację „na dofinansowanie zadań wykonanych w okresie 3 lat poprzedzających rok złożenia wniosku”, a ust. 4m dopuszcza dotację tylko na zadania, „które zostaną wykonane w roku złożenia wniosku […] lub w roku następującym”

- Ust. 4c–4o dodała jedna nowelizacja DU/2018/369 (od 1.03.2018). Wzorem był art. 76 ust. 1 ustawy o ochronie
  zabytków: pkt 1 to prace przyszłe, pkt 2 to prace przeprowadzone w ciągu 3 lat przed wnioskiem, i do pkt 2
  pasuje osobna umowa. W ustawie o grobach przeniesiono tylko odpowiednik pkt 1 (ust. 4m) oraz wzór umowy dla
  prac już wykonanych (ust. 4l). Ust. 4l nie ma więc zastosowania: żaden przepis nie pozwala udzielić dotacji,
  którą opisuje.

### D6 #40. (drobne) Ustawa o cmentarzach i chowaniu zmarłych art. 7 ust. 6: „przepis art. 6 ust. 4 ma zastosowanie również do zwłok pochowanych w tym dwudziestoletnim okresie”, a o przenoszeniu szczątków przy zmianie przeznaczenia terenu mówi dziś art. 6 ust. 7

- Ust. 4 przenumerowała na ust. 7 nowelizacja z 14.06.1991 (w życie 18.07.1991), bez zmiany art. 7 ust. 6.
  Tekst ujednolicony Sejmu ma przy tym odesłaniu przypis redakcyjny.

### D6 #41. (drobne) Ustawa o Straży Granicznej art. 11ab ust. 13 i 14: przepis o przeglądaniu bagaży i sprawdzaniu ładunków mówi o „bezzasadności […] dokonania kontroli osobistej” i o zażaleniu składanym „według miejsca dokonania kontroli osobistej”

- Kontrolę osobistą reguluje art. 11aa. Art. 11ab w tym kształcie pochodzi z DU/2018/2399; ust. 13–14 powtarzają
  wzór z art. 11aa bez zmiany nazwy czynności.
  Zamiar jest jasny, ale dosłownie sąd zawiadamia prokuratora o nieprawidłowej kontroli, której w art. 11ab nie ma.

### D6 #42. (drobne) Ustawa o zawodzie felczera art. 2c ust. 2: komisję w sprawie niezdolności felczera powołuje Naczelna Rada Lekarska (ust. 1), a „o powołaniu komisji minister właściwy do spraw zdrowia powiadamia” felczera

- Art. 2b i 2c dodała ta sama nowelizacja DU/2003/2017 (od 23.12.2003). W równoległym art. 2b ust. 2
  „o powołaniu komisji Naczelna Rada Lekarska powiadamia”. W art. 2c ust. 2 został organ z innej wersji projektu.

### D6 #43. (drobne) Ustawa o znakach Sił Zbrojnych, załączniki nr 4a i 5a: według art. 14 ust. 2 i 3 wzór strony głównej sztandaru zawierają załączniki 4 i 4a, a strony odwrotnej 5 i 5a; tymczasem załącznik 4a ma podpis „strona odwrotna”, a 5a „strona główna”

- Rysunki odpowiadają art. 14: 4a pokazuje orła w wieńcu (strona główna), 5a napis „BÓG HONOR OJCZYZNA” (strona
  odwrotna). Zamienione są tylko podpisy. Załącznik 4a w obecnym brzmieniu nadała DU/2025/295 (zał. nr 1,
  podpis „strona odwrotna” w Dzienniku Ustaw). Przypis w tekście ujednoliconym Sejmu do tego załącznika ma
  dodatkowo niewypełnione pole Worda „Błąd! Nie zdefiniowano zakładki.” (sprawdzone na wydruku z 4.07.2025).

### D6 #44. Ustawa o ochronie zdrowia psychicznego art. 18 ust. 6 pkt 3 i ust. 7: dla tej samej sytuacji z ust. 5 (o przymusie decyduje kierujący akcją medycznych czynności ratunkowych) ust. 6 pkt 3 dopuszcza „przytrzymanie, przymusowe podanie leków lub unieruchomienie”, a ust. 7 – tylko „przytrzymanie lub unieruchomienie”

- Ust. 6 w obecnym brzmieniu nadała DU/2017/2439 (od 1.01.2018), która zmieniła w art. 18 ust. 4, 6, 9 i 11,
  ale nie ust. 7. Od tego dnia dwa przepisy wyznaczają różne katalogi środków dla tej samej sytuacji, bez reguły
  kolizyjnej. Różnica dotyczy najbardziej ingerującego środka (przymusowe podanie leków przez zespół ratownictwa).
  Pochodzenia ust. 7 nie ustaliliśmy (brak w pobranych nowelizacjach).

### D6 #45. (drobne) Ustawa o zakazie stosowania wyrobów zawierających azbest art. 7a ust. 6: uprawnienia przysługują „również pracownikom zatrudnionym w zakładach, które, zgodnie z art. 1 ust. 3, produkują wyroby zawierające azbest”, a od 1.06.2009 art. 1 ust. 3 nie dopuszcza żadnej produkcji

- W brzmieniu z DU/2005/72 art. 1 ust. 3 wyłączał zakaz produkcji z ust. 1 dla diafragm i wałów z azbestu
  chryzotylowego. DU/2009/106 (od 1.06.2009) zastąpiła go dopuszczeniem „wprowadzania do obrotu i stosowania”
  na podstawie załącznika XVII REACH. Art. 7a ust. 6 od tego dnia nie ma adresatów.

### D6 #46. (drobne) Ustawa o wykonywaniu mandatu posła i senatora art. 8 ust. 1: „W zawiadomieniu, o którym mowa w art. 7c ust. 1, Marszałek […] wyznacza termin”, a zawiadomienie posła o treści wniosku jest dziś w art. 7c ust. 1b

- W brzmieniu z DU/2003/1301 art. 7c ust. 1 zawierał „zawiadamiając jednocześnie posła lub senatora”; później
  ust. 1 podzielono na ust. 1, 1a i 1b bez zmiany art. 8 ust. 1 (nowelizacji dzielącej nie ustaliliśmy).

### D6 #47. (drobne) Ustawa o zaopatrzeniu emerytalnym żołnierzy zawodowych art. 31 ust. 5: odwołanie do sądu „w przypadku niewydania […] decyzji w terminie określonym w ust. 3”, a ust. 3 nie określa terminu; 60 dni jest w ust. 3a

- Kiedy dodano ust. 3a, nie ustaliliśmy. Zamiar jasny, dosłownie odesłanie trafia w przepis bez terminu.

### D6 #48. (drobne) Ustawa o listach zastawnych i bankach hipotecznych art. 30 ust. 1 pkt 2: powiernik sprawdza wartość „zgodnie z regulaminem, o którym mowa w art. 22 ust. 2”, a regulamin określa art. 22 ust. 5 (ust. 2 to ekspertyza)

- Art. 12a ust. 3 i art. 22 ust. 5 tej ustawy odsyłają do regulaminu „z art. 22 ust. 5” poprawnie.

### D6 #49. Ustawa o zapobieganiu zanieczyszczaniu morza przez statki art. 36a pkt 11 i art. 37 pkt 23: kara do 50 000 SDR za to, że kapitan „nie informuje portu […] o odpadach ze statków […] zgodnie z art. 10 ust. 7”, i kara za to, że „nie zdaje odpadów ze statków do portowych urządzeń […] zgodnie z art. 10 ust. 6”; tymczasem obowiązek informacyjny to art. 10 ust. 2–3, obowiązek zdania odpadów to ust. 7, a ust. 6 to upoważnienie do rozporządzenia w sprawie wzoru formularza

- Art. 10 w obecnym brzmieniu i oba przepisy sankcyjne dodała ta sama ustawa o portowych urządzeniach do odbioru
  odpadów ze statków (DU/2022/1250 art. 34 pkt 3, 8 i 9, od 14.09.2022). Jej art. 38 poprawnie traktuje art. 10
  ust. 6 jako upoważnienie („przepisów wykonawczych wydanych na podstawie art. 10 ust. 6”). Błąd jest więc od
  uchwalenia: oba przepisy karne opisują czyn przez odesłanie do ustępu o innej treści. Kara z art. 37 pkt 23
  dosłownie dotyczy niezdania odpadów „zgodnie z” delegacją do wzoru formularza, a kara z art. 36a pkt 11
  niepoinformowania portu „zgodnie z” przepisem, który nakazuje zdać odpady. Przy zasadzie określoności sankcji
  oba przepisy są w najlepszym razie wątpliwą podstawą kary.
- Przepisy wdrażają dyrektywę 2019/883, która wymaga skutecznych sankcji za oba obowiązki.

### D6 #50. (drobne) Ustawa o rehabilitacji zawodowej i społecznej art. 6c ust. 3g: „ustalenie poziomu potrzeby wsparcia, o którym mowa w art. 4b ust. 2”, a poziom potrzeby wsparcia określa art. 4b ust. 3; ust. 2 wymienia tylko osoby, którym potrzebę się ustala

- Art. 6b⁵ ust. 1 i 3 tej ustawy odsyłają w tej sprawie poprawnie do „art. 4b ust. 3”.

### Niezaliczone (druga partia)

- Nie przeczytane z paczek 12–20 (pewność ≤ 0,7, zostawione na koniec): publiczna służba krwi 17 ust. 12 / 6 ust. 6,
  doradztwo podatkowe 6 ust. 2 / 7 ust. 4, PAP 7, posłowie 2 ust. 4/5, czystość w gminach 6i/6m, przepisy
  wprowadzające reformę administracji 19a, Kościół Ewangelicko-Metodystyczny 38, województwo 85, działy 13a/28.

- Ustawa o zryczałtowanym podatku dochodowym art. 57h ust. 1: „1 % podatku należnego”, a art. 21b ust. 1 od
  zmiany na 1,5 % – 1,5 %. Przepis covidowy, warunkowy (stan epidemii ogłoszony z powodu COVID-19), dziś nie działa.

### Odrzucone (druga partia)

- Ustawa o partiach politycznych art. 21 ust. 1 → art. 12 ust. 2: ust. 2 rozszerza „wpis” na zmianę wpisu, więc
  odesłanie trafia.
- Ustawa o doradztwie podatkowym art. 24a ust. 3: po upływie okresu z art. 24 ust. 6 kandydat składa zwykły wniosek
  z art. 21 ust. 1; celowe.
- Ustawa o stosunku Państwa do Kościoła Adwentystów Dnia Siódmego art. 31 ust. 5: w tekście nie ma odesłania do
  art. 37, które opisał model (cytat niezweryfikowany).

### D6 #51. Ustawa o organizacji rynków owoców i warzyw oraz rynku chmielu art. 40 ust. 4 pkt 1 lit. b: grzywna dla tego, kto „wbrew obowiązkowi określonemu w art. 13 ust. 1 […] pkt 4 – nie przekazuje informacji o szacunkowych kwotach wkładu Unii Europejskiej […] do funduszu operacyjnego”, a od 3.10.2015 te informacje wymienia art. 13 ust. 1 pkt 6; pkt 4 to zmiany programu operacyjnego

- DU/2015/1419 nadała nowe brzmienie art. 13 ust. 1 (pkt 1–6) i w tej samej zmianie przepisała art. 40 ust. 4
  pkt 2–6, nie ruszając pkt 1 lit. b. Przepis karny (wykroczenie, grzywna) opisuje czyn słowami z pkt 6, a wskazuje
  pkt 4. Przy zasadzie określoności to wątpliwa podstawa odpowiedzialności.

### D6 #52. (drobne) Ustawa o zapasach ropy naftowej art. 21b ust. 7: oświadczenie dla producenta gazu płynnego (LPG) przekazuje się „w przypadku, o którym mowa w ust. 3”, a ust. 3 dotyczy paliw „z wyłączeniem gazu płynnego (LPG)”; przypadek LPG opisuje ust. 6

- Brzmienie od DU/2014/900 (od 22.07.2014). Ust. 4 jest odpowiednikiem dla ust. 3 i powołuje go poprawnie; ust. 7
  skopiowano z ust. 4 bez zmiany numeru.

### D6 #53. (drobne) Ustawa o bezpieczeństwie żywności i żywienia art. 42 ust. 4 i 5: atesty na grzyby świeże i suszone „według wzoru określonego na podstawie art. 44 pkt 3”, a art. 44 pkt 3 to wykaz przetworów grzybowych; wzory atestów to art. 44 pkt 5

### D6 #54. (drobne) Ustawa o zbiorowym zaopatrzeniu w wodę art. 4i ust. 6: ocenę ryzyka przechowuje się 12 lat, „a w przypadku, o którym mowa w ust. 6, przez okres dłuższy” – ust. 6 odsyła do samego siebie

- Najpewniej chodziło o ust. 5 (ołów jako potencjalne ryzyko i ustalona częstotliwość badań).

### D6 #55. (drobne) Ustawa o zasadach prowadzenia polityki rozwoju art. 14lg pkt 5: audyt „zgodnie z wymogami wynikającymi z rozporządzenia 2021/214”; w całej ustawie 37 razy „2021/241” (Instrument na rzecz Odbudowy i Zwiększania Odporności), „2021/214” tylko tutaj

### D6 #56. Ustawa o SKW oraz SWW art. 10 ust. 1b i 1d: żołnierzom w zespołach zadaniowych SWW (ust. 1b) i SKW (ust. 1d) „przysługują uprawnienia, o których mowa w art. 26, art. 28 i art. 30”; tymczasem art. 26 to czynności funkcjonariuszy SWW (dla SKW – art. 25), a art. 30 to użycie środków przymusu i broni przez funkcjonariuszy SKW (dla SWW – art. 30a)

- Od DU/2013/628 (5.06.2013) art. 30 dotyczy wyłącznie SKW, a SWW ma osobny art. 30a. Ust. 1b dla zespołów SWW
  dodała DU/2016/904 (2.07.2016) z odesłaniem do art. 30 zamiast 30a. Ust. 1d dla zespołów SKW dodała DU/2022/655
  (23.04.2022), kopiując ust. 1b słowo w słowo, z odesłaniem do art. 26 (SWW) zamiast 25 (SKW). Każdy z dwóch
  przepisów powołuje w połowie przepisy drugiej służby. Najistotniejsza różnica: podstawa użycia środków przymusu
  bezpośredniego i broni palnej przez żołnierzy w zespołach SWW (katalogi z art. 30 i 30a się różnią).

### D6 #57. (drobne) Ustawa o giełdach towarowych art. 2: dwa punkty 21 i dwa punkty 22; pkt 22 i 23 definiują manipulację i próbę manipulacji przez „rozporządzenie wymienione w pkt 21”, a pierwszy pkt 21 to rozporządzenie 1031/2010 (aukcje uprawnień), drugi – rozporządzenie 1227/2011 (REMIT)

- Pkt 21–22 (1031/2010, platforma aukcyjna) dodała DU/2015/1223 art. 113 (od 9.09.2015); druga para pochodzi
  z innej nowelizacji. Merytorycznie chodzi o REMIT (manipulacja z art. 2 pkt 2 rozporządzenia 1227/2011), ale
  odesłanie do „pkt 21” jest dwuznaczne. Dodatkowo 1031/2010 utraciło moc 20.12.2023 (D8).

### D6 #58. (drobne) Ustawa o sporcie: dwa różne art. 38a – „powszechne korzystanie ze środowiska” (boiska, korty, pumptracki) i ochrona prawna sędziego sportowego

- Dwie nowelizacje dodały artykuł o tym samym numerze; odesłanie do „art. 38a” nie identyfikuje przepisu.

### D6 #59. (drobne) Ustawa o Karcie Dużej Rodziny art. 36 ust. 1: limit wydatków na lata 2017–2028 „wynosi 1 541,55 mln zł”, a suma limitów rocznych w pkt 1–12 daje 1 542,55 mln zł

- Każdy limit roczny zgadza się z sumą swoich lit. a–d; rozjeżdża się tylko kwota łączna. Kwotę łączną i pkt 7–12
  ustaliła nowelizacja DU/2023/1429 (od 10.08.2023). Różnica 1 mln zł; nie wiadomo, czy błędna jest suma, czy
  któryś limit roczny.

### D6 #60. Ustawa o biegłych rewidentach art. 162 ust. 2 pkt 2 i art. 159 ust. 5a: łączna kara pieniężna „nie może przekraczać […] kwoty 250 000 zł ani nie może być niższa od najwyższej z orzeczonych kar pieniężnych”, a od 1.01.2019 pojedyncza kara z art. 159 ust. 5a może wynosić do 500 000 zł

- Art. 159 ust. 5a (dodany przez DU/2018/2243) podniósł górną granicę kary pieniężnej dla przewinień związanych
  z badaniem JZP i emisją instrumentów finansowych; art. 162 ust. 2 pkt 2 zachował pułap 250 000 zł. Przy dwóch
  przewinieniach i jednej karze powyżej 250 000 zł obie reguły kary łącznej nie dają się spełnić naraz.

### D6 #61. (drobne) Specustawa jądrowa (DU/2011/789) art. 35a ust. 5: karę uiszcza się „w terminie 14 dni od dnia doręczenia postanowienia, o którym mowa w ust. 2”, a ust. 2 dotyczy skarg do sądu administracyjnego; postanowienie wymierzające karę jest w ust. 4

- Zdanie drugie tego samego ustępu poprawnie mówi o „karze, o której mowa w ust. 4”.

### D6 #62. (drobne) Ustawa o przeciwdziałaniu zagrożeniom przestępczością na tle seksualnym art. 22e ust. 7: minister może powołać do grupy „ekspertów z dziedziny wskazanej w ust. 2 lub innej dziedziny”, a ust. 2 mówi tylko, że członków Zespołu powołuje minister; dziedziny stałych ekspertów wymienia ust. 4

- Błąd jest w brzmieniu nadanym przez DU/2023/1606 (od 15.02.2024); przeczytane w tekście nowelizacji, ust. 2 i 4
  miały tam to samo brzmienie co dziś.

### D6 #63. (drobne) Ustawa o nieodpłatnej pomocy prawnej art. 11c: program kursu doszkalającego uwzględnia „ostatnie zamieszczone wnioski, o których mowa w art. 12 ust. 2”, a od 16.05.2020 art. 12 ust. 2 to upoważnienie wicestarosty do przekazania informacji; wnioski z analizy są w art. 12 ust. 5

- Art. 11c (DU/2018/1467, od 1.01.2019) odsyłał poprawnie: wtedy art. 12 ust. 2 brzmiał „Wnioski z analizy
  informacji…”. DU/2020/875 nadała art. 12 nowe brzmienie (wstawione ust. 2–4, wnioski przeszły do ust. 5),
  art. 11c został bez zmian.

### D6 #64. (drobne) Ustawa o drodze wodnej łączącej Zalew Wiślany z Zatoką Gdańską (DU/2017/820) art. 24 ust. 3: jeżeli „nie dojdzie do zawarcia porozumienia, o którym mowa w ust. 1”, warunki zajęcia terenu ustala wojewoda; ust. 1 daje prawo nieodpłatnego zajęcia terenu, porozumienie przewiduje ust. 2

- Art. 24 nie był nowelizowany; błąd od uchwalenia.

### D6 #65. (drobne) Ustawa o wspieraniu rozwoju sektora rybackiego z udziałem EFR (DU/2009/619) art. 27 ust. 2 pkt 2: pomoc wypłacona w wysokości wyższej niż określona „w umowie o dofinansowanie lub w decyzji, o której mowa w art. 9 pkt 4 lit. b”, a decyzja to art. 9 pkt 4 lit. a, lit. b to umowa

- W nowelizacjach nie znaleźliśmy zmiany art. 9 pkt 4 ani art. 27 ust. 2 (tekst pierwotny w cache jest skanem bez
  warstwy tekstowej, więc brzmienia z 2009 r. nie sprawdziliśmy). Program 2007–2013 jest zamknięty; znaczenie
  praktyczne małe.

### D6 #66. (drobne) Ustawa o kredycie konsumenckim art. 59d ust. 1b: „W zawiadomieniu, o którym mowa w ust. 2”, podmiot z innego państwa EOG wskazuje swoje organy nadzorcze; zawiadomienie KNF przewiduje ust. 1a, a ust. 2 dotyczy przeliczania minimalnego kapitału zakładowego

- Ust. 1a i 1b dodała DU/2022/2339 (od 18.05.2023); błąd jest w brzmieniu nowelizacji.

### D6 #67. (drobne) Ustawa o działalności ubezpieczeniowej i reasekuracyjnej art. 145 ust. 2: w artykule o powództwie o stwierdzenie nieważności uchwały walnego zgromadzenia TUW legitymację określa zdanie „Prawo do wytoczenia powództwa o uchylenie uchwały […] przysługuje osobom, o których mowa w art. 144 ust. 2”

- Powództwo o uchylenie reguluje art. 144 (jego ust. 2 to dosłownie ten krąg osób); ust. 3 art. 145 znów mówi
  o stwierdzeniu nieważności. Wzorzec KSH (art. 425 § 2) mówi tu o powództwie o stwierdzenie nieważności.
  Brzmienie od uchwalenia (sprawdzone w DU/2015/1844). Skutek: art. 145 nie mówi wprost, kto może żądać
  stwierdzenia nieważności.

### D6 #68. (drobne) Ustawa o rybołówstwie morskim art. 54 ust. 5: zmiany kwot uwzględnia się w zezwoleniach „armatorów zrzeszonych w tej organizacji”, a w art. 54 nie ma już żadnej organizacji

- W brzmieniu pierwotnym „tej organizacji” odnosiło się do uznanej organizacji producentów z ust. 2–4.
  DU/2017/1273 (od 13.07.2017) nadała ust. 2 nowe brzmienie (wniosek armatora), uchyliła ust. 3 i zmieniła ust. 4,
  a ust. 5 zostawiła.

### D6 #69. Ustawa o funduszach promocji produktów rolno-spożywczych art. 7 ust. 2 pkt 1: dochodami funduszy promocji są „wpłaty, o których mowa w art. 3 ust. 1, 2 i 6a”; od 1.08.2019 jedyne wpłaty na Fundusz Promocji Roślin Oleistych są w art. 3 ust. 2a

- Ust. 2a dodała DU/2019/1318; art. 7 ust. 2 pkt 1 ma brzmienie z DU/2016/2170 i nie został uzupełniony. Zamknięty
  katalog dochodów nie obejmuje głównego dochodu jednego z dziesięciu funduszy.

### D6 #70. (drobne) Ustawa o uzyskiwaniu tytułu specjalisty w dziedzinach mających zastosowanie w ochronie zdrowia art. 46 pkt 11: rozporządzenie określa „wysokość wynagrodzenia za wykonywanie czynności kontrolnych, o którym mowa w art. 25 ust. 4”, a wynagrodzenie członków zespołu kontrolnego jest w art. 25 ust. 14 pkt 1; ust. 4 to uprawnienia zespołu

- Brzmienie od uchwalenia (sprawdzone w DU/2017/599).

### D6 #71. (drobne) Ustawa o pracy na morzu art. 18 ust. 9: opłata za audyt agencji zatrudnienia 200 zł „dla agencji zatrudniającej do 2 pracowników” i 500 zł „dla agencji zatrudniającej od 2 do 5 pracowników”; agencja z dwoma pracownikami mieści się w obu przedziałach

- Brzmienie od uchwalenia (sprawdzone w DU/2015/1569).

### D6 #72. (drobne) Ustawa o postępowaniu kompensacyjnym w podmiotach o szczególnym znaczeniu dla polskiego przemysłu stoczniowego art. 118 ust. 2: odszkodowanie 30 000 zł przy stażu „więcej niż 5 lat, lecz mniej niż 10 lat”, 45 000 zł przy „więcej niż 10 lat, lecz mniej niż 25 lat”, 60 000 zł przy „więcej niż 25 lat”; staż równo 10 albo 25 lat nie mieści się w żadnym przedziale

- Pkt 1 („nie przekracza 5 lat”) domyka przedział tylko na granicy 5 lat. Przepis dotyczył wypłat z 2009 r.;
  brzmienia pierwotnego nie porównaliśmy (PDF z kodowaniem znaków nieczytelnym dla ekstrakcji).

### D6 #73. (drobne) Ustawa o towarach paczkowanych art. 29 ust. 3: importer butelek miarowych informuje o zmianach danych dyrektora okręgowego urzędu miar „właściwego ze względu na siedzibę albo miejsce zamieszkania producenta”; zgłoszenie z ust. 1 składa do urzędu właściwego dla importera

- Zdanie przeniesione z art. 28 ust. 3 (obowiązek producenta) bez zmiany ostatniego słowa. Dla butelek z importu
  producent zwykle ma siedzibę za granicą, więc urzędu „właściwego dla producenta” nie ma. Od uchwalenia
  (sprawdzone w DU/2009/740).

### D6 #74. Ustawa o zapobieganiu oraz zwalczaniu zakażeń i chorób zakaźnych art. 19 ust. 2a: szczepienie w aptece i badanie kwalifikacyjne farmaceuty „podlegają finansowaniu ze środków Funduszu”, a „Fundusz” to w tej ustawie od 27.01.2022 Fundusz Kompensacyjny Szczepień Ochronnych (art. 17a ust. 1)

- Ust. 2a dodała DU/2023/1938 (od 1.10.2023), ustawa zmieniająca ustawę o refundacji, w której „Fundusz” znaczy
  Narodowy Fundusz Zdrowia. Ta sama nowelizacja w art. 17 ust. 5e pisze o NFZ pełną nazwą. Intencja (NFZ) jest
  czytelna z kontekstu, literalnie przepis wskazuje fundusz, którego środki art. 17b ust. 4 przeznacza wyłącznie
  na świadczenia kompensacyjne i koszty ich obsługi.

### D6 #75. (drobne) Ustawa o produktach biobójczych art. 44 ust. 3: przy odnowieniu pozwolenia na taki sam produkt (ust. 2 pkt 3 lit. h) opłata jest jednocześnie pobierana „za ocenę kompletności wniosku oraz za jego ocenę merytoryczną” (pkt 1: „lit. a, c, d, f–h, j oraz k”) i „uzależniona od zakresu oceny” (pkt 2: „lit. b, e oraz h”)

- Brzmienie nadane przez DU/2025/1716 (od 6.02.2026). Pozostałe odnowienia (lit. b i e) są tylko w pkt 2, więc
  najpewniej w pkt 1 miało być „f, g”.

### D6 #76. Ustawa o rynku mocy art. 85 ust. 2 pkt 5: kara pieniężna dla operatora za „nieopublikowanie wyników aukcji wstępnych w terminie, o którym mowa w art. 9 ust. 8”, a art. 9 ust. 8 to termin 7 dni na poinformowanie uczestnika o przyjęciu oferty; termin publikacji wyników (5 dni roboczych) jest w art. 9 ust. 9

- W brzmieniu pierwotnym (DU/2018/9) art. 9 ust. 9 zakazywał publikacji przed zakończeniem aukcji mocy, a ust. 8
  też nie określał terminu publikacji, więc odesłanie było chybione od początku. Termin publikacji dała ust. 9
  dopiero DU/2021/1505 (od 1.09.2021); art. 85 ust. 2 pkt 5 nie został poprawiony. Przepis sankcyjny odsyła do
  ustępu, który nie zawiera sankcjonowanego obowiązku.

### D6 #77. (drobne) Ustawa o krajowym systemie cyberbezpieczeństwa art. 93 ust. 11 pkt 1: mechanizm korygujący dotyczy identyfikacji „podmiotów kluczowych i podmiotów ważnych” oraz analizy podmiotów „pod kątem uznania ich za operatora usługi kluczowej”; po nowelizacji NIS2 ustawa nie zna już operatorów usług kluczowych

- Brzmienie nadane przez DU/2026/252 (od 3.04.2026): ta sama nowelizacja zastąpiła operatorów usług kluczowych
  podmiotami kluczowymi i ważnymi, a w tym punkcie zostawiła stary termin w drugiej połowie zdania.

### D6 #78. (drobne) Ustawa o środkach nadzwyczajnych ograniczających ceny energii elektrycznej, rozdział o składce solidarnościowej: art. 29a ust. 3 odsyła do „dochodu, o którym mowa w ust. 2 ust. 1 pkt 2”, a art. 29b ust. 3 do „zakresów określonych w ust. 12 pkt 1”, choć art. 29b ma cztery ustępy

- Chodzi o art. 29a ust. 1 pkt 2 i art. 29b ust. 1 pkt 1. Oba przepisy w brzmieniu nadanym przez DU/2023/1785
  (od 19.09.2023). Składka dotyczy roku 2022, więc znaczenie praktyczne już małe.

### D6 #79. (drobne) Ustawa o Centralnym Porcie Komunikacyjnym art. 120s ust. 2: przy zgodzie na zwolnienie z zakazu pozwolenie na budowę wydaje się na podstawie miejscowego planu, a „Przepisu art. 120m ust. 7 pkt 1 nie stosuje się”; art. 120m ust. 7 pkt 1 dotyczy wniosku o rezerwację, a wyłączenie miejscowego planu jako podstawy pozwoleń jest w art. 120m ust. 8 pkt 1

- Brzmienie z ustawy o usprawnieniu procesu inwestycyjnego CPK (DU/2022/1846), bez późniejszych zmian.

### Niezaliczone (trzecia partia)

- Ustawa o muzeach: „Art. 31a. (uchylony)” na końcu rozdziału 4 i nowy art. 31a otwierający rozdział 4a; ponowne
  użycie numeru uchylonej jednostki, sprzeczne z zasadami techniki prawodawczej, ale bez dwuznaczności treści.
- Ustawa o zawodach lekarza art. 19g: dwa ust. 1a (e-learning i kształcenie na odległość); do sprawdzenia, czy
  jeden nie jest brzmieniem przyszłym bez oznaczenia.
- Ustawa o psychologach art. 47 ust. 3: „z zastrzeżeniem art. 18 ust. 4” przy orzeczeniach dyscyplinarnych, a art. 18
  ust. 4 to odwołanie od odmowy wpisu do rejestru praktyk; do sprawdzenia (prawdopodobny błąd, historia nieustalona).
- Ustawa o działalności leczniczej art. 94 ust. 1–2: „z zastrzeżeniem art. 93 ust. 3 i 4” (okres do 3 miesięcy)
  i jednocześnie okres rozliczeniowy do 4 miesięcy w ust. 2. Da się czytać zastrzeżenie jako dotyczące tylko norm
  dobowych; wątpliwe.
- Ustawa o komórkach, tkankach i narządach art. 39 ust. 5–6: wymóg pozwolenia z art. 26 ust. 2 i jednocześnie
  wyłączenie art. 26 ust. 1 i 2 z innym organem (minister). Najpewniej wyłączenie dotyczy trybu, nie wymogu.

### Odrzucone (trzecia partia)

- „Wzory protokołów, o których mowa w […] ust. 9” w ustawach o CBA (art. 14ac), Żandarmerii (17c), ABW (23c):
  ust. 9 poucza o prawie do żądania protokołu, więc protokół jest w nim „mowa”; ten sam wzorzec co Policja 15f
  i SG 11ac, odrzucone wcześniej.
- Ustawa o obrocie z zagranicą towarami strategicznymi art. 9 ust. 2 pkt 5 lit. c i 24a: rozporządzenie z art. 27b
  ma uwzględniać „rodzaje uzbrojenia”; spójne.
- Materiały wybuchowe art. 62x ust. 1 pkt 15 → pkt 8 (rejestr jest „o którym mowa” także w pkt 8).
- Ochrona roszczeń pracowniczych art. 46 ust. 3: przepis przejściowy z 2006 r., wyczerpany.
- Ustawa o kosztach sądowych w sprawach cywilnych: dwa art. 32 to oznaczenie Sejmu (nawias kwadratowy) dla brzmienia
  zastępowanego przez zmianę z odroczonym wejściem w życie; artefakt redakcyjny.
- Transport drogowy art. 87 ust. 2 → art. 33 ust. 10 (wypis jest w ust. 10 wymieniony); ochrona odmian roślin
  art. 30 ust. 5 (zakaz dalszej sublicencji, spójne).

### Wątpliwe, niezaliczone

- Karta Nauczyciela art. 85n ust. 6 i 7 (od DU/2016/668): ust. 6 daje zażalenie na postanowienie o odmowie
  wznowienia postępowania dyscyplinarnego, ust. 7 mówi, że to postanowienie „jest ostateczne”. Ust. 7 da się
  czytać jako przepis o postanowieniu komisji odwoławczej; napięcie redakcyjne, nie pewny błąd.
- Ustawa o działalności kulturalnej art. 21b ust. 2 (od DU/1998/668): „zwolnienie nie dotyczy obiektów wpisanych
  do rejestru, o którym mowa w art. 14 ust. 4”, a art. 14 dotyczy rejestru instytucji kultury, w którym obiektów
  się nie wpisuje. Najpewniej chodziło o rejestr zabytków; nie da się tego ustalić z tekstu.
- Ustawa o PSP art. 81a ust. 1 pkt 5: „kwatery mieszkaniowej” (dwukrotnie) w przepisie, który poza tym używa
  wyłącznie „kwatery tymczasowej”; termin nigdzie niezdefiniowany.
- Ustawa o PSP art. 95d: „fundusz nagród i zapomóg, o którym mowa w art. 95 i art. 95b”, a art. 95 to nagroda roczna.
- Ustawa o PSP art. 97e ust. 1: progi „25 lat, ale nie więcej niż 28 lat i 6 miesięcy” i „28 lat i 6 miesięcy”
  stykają się w jednym dniu; „albo” i kolejność wskazują wyższe świadczenie.
- Ustawa o finansach publicznych art. 196 ust. 2: „państwowych funduszy celowych, o których mowa w art. 9 pkt 8”,
  a państwowe fundusze celowe to art. 9 pkt 7 (art. 78d odsyła poprawnie do pkt 7). Da się czytać jako fundusze
  zarządzane przez ZUS i KRUS (pkt 8; ust. 3 tak je nazywa); niezaliczone.
- Ustawa o leczeniu niepłodności art. 98 ust. 2 pkt 4: „przepisach wydanych na podstawie art. 52 ust. 3”, a
  delegacja jest w art. 52 ust. 4 (art. 52 nienowelizowany, więc błąd od uchwalenia). Przepis przejściowy z 2015 r.,
  wyczerpany; niezaliczone.
- Ustawa o wspieraniu termomodernizacji i remontów art. 23 ust. 2: Fundusz przejmuje aktywa Funduszu
  Termomodernizacji „utworzonego na podstawie ustawy, o której mowa w art. 30”, a ustawę z 1998 r. uchyla art. 31
  (art. 30 to przepis przejściowy). Błąd od uchwalenia (DU/2008/1459), przepis jednorazowy z 2009 r.; niezaliczone.
- Ustawa o zawodach pielęgniarki i położnej art. 43 ust. 5 i art. 48 ust. 2: dane osób, których prawo
  wykonywania zawodu wygasło, „są usuwane z rejestrów, o których mowa w ust. 3 i 4, po upływie 15 lat”, a art. 48
  ust. 2 stanowi, że dane z rejestrów okręgowych rad „nie mogą być z nich usunięte”. Ust. 3 i 4 dotyczą Centralnego
  Rejestru (ust. 4 tylko wskazuje źródło danych), więc da się czytać art. 43 ust. 5 jako przepis o rejestrze
  centralnym; napięcie, nie pewny błąd.
- Ustawa o Służbie Ochrony Państwa art. 111 ust. 3: „Ochrona, o której mowa w ust. 1, nie przysługuje” przy
  zwolnieniu z art. 107 ust. 1 pkt 5 i ust. 2 pkt 2, a te podstawy ust. 2 już objął krótszą, 3-miesięczną ochroną.
  Może chodzić o wyłączenie ochrony z ust. 2; z tekstu nie da się tego rozstrzygnąć.
- Ustawa o systemie instytucji rozwoju art. 21b ust. 6: „Do emisji skarbowych papierów wartościowych, o których
  mowa w ust. 7”, a art. 21b ma ust. 1–6 (chodzi o ust. 1). Oczywisty błąd, ale w przepisie o emisji w 2020 r.,
  wyczerpanym; niezaliczone.
- Ustawa o szczególnej ochronie odbiorców paliw gazowych (DU/2022/2687) art. 84 ust. 2: „Środki, o których mowa
  w ust. 2” (samoodesłanie, chodzi o ust. 1); przepis o przekazaniu środków w 2022 r., wyczerpany; niezaliczone.
- Ustawa o wspieraniu i resocjalizacji nieletnich art. 186 ust. 3 („z zastrzeżeniem art. 15 ust. 4 i 5 oraz
  art. 233”) przy kierowaniu do okręgowego ośrodka wychowawczego, a art. 233 dotyczy zakładu poprawczego;
  ustawa o pomocy publicznej na ratowanie lub restrukturyzację art. 24 ust. 1 pkt 1 lit. a („plan restrukturyzacji,
  o którym mowa w art. 29 ust. 6”, a tam jest uproszczony plan dla MŚP). Do dokładniejszego sprawdzenia.
- Ustawa o drogach publicznych art. 24mb: sprawozdanie dla Komisji „do dnia 31 października danego roku”, a ocena
  bezpieczeństwa, z której wynika, „do dnia 31 grudnia danego roku”. Dyrektywa 2008/96/WE rozkłada te terminy na
  różne lata; ustawa może to robić przez cykl, nie liczymy.

### Odrzucone (piąta fala, pierwsze paczki)

- DU/1989/36 (Fundusz Obsługi Zadłużenia Zagranicznego) art. 3, 7 ust. 1, 8 ust. 1: „od 5 do 1 osób”, dwa
  razy pkt 1), brak pkt 5. Tekst to OCR skanu z 1989 r. („Fundl,lszu”, „Srodki”); 7 czytane jako 1. Artefakt OCR.
- Ustawa o SG art. 30 dwukrotnie: pierwszy w nawiasie kwadratowym to oznaczenie Sejmu dla brzmienia zastępowanego
  zmianą, która jeszcze nie weszła w życie. Artefakt redakcyjny.
- Prawo geodezyjne art. 45a ust. 3: zwolnienie z egzaminu osób z art. 44a ust. 1 pkt 3 (absolwenci studiów) jest
  celowe; art. 44a ust. 1 w ogóle nie wymaga znajomości przepisów, wymaga jej tylko ust. 2 pkt 5.
- Ustawa o drogach publicznych art. 10 ust. 5a1: zakaz dotyczy byłego odcinka drogi krajowej z ust. 5; spójne.
- Ustawa o radiofonii i telewizji art. 16a ust. 2 i 2a: ust. 2a dotyczy transmisji bez przerw; zgodne z dyrektywą.
- DU/1957/137 art. 11 ust. 2 („prezydium rady narodowej”): przepis epizodyczny, termin 18 miesięcy z 1957 r.
- Ustawa o opłacie reklamowej art. 17a ust. 5; ustawa o samorządzie gminnym art. 5c ust. 2d; rybactwo art. 27a
  i 27b (różne czyny); SG art. 11ac; KIRP art. 60 pkt 11b i 227 ust. 3; opłaty w sprawach karnych art. 3, 7 i 17:
  przeczytane, bez wady albo z wyraźną regułą kolizyjną.
- Ustawa o wymianie informacji podatkowych art. 90b pkt 8 i 90c pkt 7: przeczytane, bez wady.
- Ustawa o termomodernizacji art. 11m ust. 1 („czynnościach, o których mowa w art. 2 pkt 19”): definicja grantu OZE
  wymienia te czynności (zakup, montaż, budowa, modernizacja instalacji); spójne.
- Specustawa lotniskowa (DU/2009/340) art. 4 i 4a: termin z art. 4 (31.12.2015) upłynął, DU/2016/1573 dodała
  art. 4a z nowym terminem (dziś 31.12.2030). Technika wątpliwa, ale bez sprzeczności w czasie.
- Ustawa o systemie powiadamiania ratunkowego art. 30 ust. 2 (odesłanie do uchylonego art. 17): przepis przejściowy
  z 3-letnim terminem, wyczerpany.
- Ustawa o rybołówstwie morskim art. 126 ust. 1 i 3: delegacja z ust. 3 (8–20-krotność) odpowiada karze za
  powtórne naruszenie z ust. 2 i wymienia „powtarzalność naruszeń”; nieprecyzyjne, nie sprzeczne.
- Ustawa o służbie cywilnej art. 113 ust. 2 i 5 (2 lata na wszczęcie, 4 lata karalności); ustawa o pracy na morzu
  art. 44 ust. 2 i 3 (56 godzin normy, 72 godziny maksimum z MLC); ustawa o bateriach art. 8 ust. 1 i 9 ust. 2 pkt 2
  (próg Hg z dyrektywy 2006/66/WE); ustawa o pracownikach samorządowych art. 27 ust. 2 i 8 (wyjątek dla oceny
  negatywnej); ustawa o informowaniu o cenach art. 25 (przepis przejściowy do 31.12.2015): przeczytane, bez wady.
- Ustawa o CEIDG art. 43 ust. 1 i 1a oraz ustawa o zarządzie sukcesyjnym art. 59 ust. 3: kolizja wynika z zestawienia
  brzmienia obecnego i przyszłego w nawiasach; artefakt redakcyjny.
- Ustawa o kosztach komorniczych art. 48 ust. 5 (dolna granica 200 zł przy opłatach minimalnych 150 zł): wyklucza
  obniżenie małych opłat, ale nie jest sprzeczne. Prawo przedsiębiorców art. 55 ust. 3–6: ust. 4 to wyraźny wyjątek.
- Przepisy przejściowe z odesłaniem do uchylonych jednostek, wyczerpane: SOP art. 370 (art. 180), AML art. 190
  (art. 85), finansowanie zadań oświatowych art. 96 (rok 2018) i art. 146 pkt 2.
- Ustawa COVID-19 (DU/2020/374) art. 15zzs8 odsyła do uchylonego art. 15zzs1: przepis epizodyczny, martwe
  odesłanie typu D3.
- Paczki 84–100: odesłania w przepisach o wejściu w życie lub utracie mocy do jednostek uchylonych później
  (DU/2022/1459 art. 79, DU/2022/1488 art. 93, DU/2024/1222 art. 68), wzory oświadczeń z DU/2022/1477, przepisy
  przejściowe (DU/2023/650 art. 54, ustawa o rezerwach strategicznych art. 79), ustawa o cenach ciepła art. 12a
  ust. 10 (art. 3a ust. 1 wymienia przedsiębiorstwo): odrzucone. Nieprzeczytane z paczki 100: DU/2026/1003
  art. 107 ust. 9 i art. 60 ust. 3 z 63 ust. 4, DU/2026/1098 art. 23 ust. 2 i 4.
- Ustawa o pomocy państwa w wychowywaniu dzieci art. 51: przepis przejściowy z 2016 r., odsyła do art. 13 ust. 5
  pkt 3 w brzmieniu pierwotnym, gdzie pkt 3 to systemy banków (sprawdzone w DU/2016/195); poprawne w swoim czasie.


### Fala 5, wskazania o niższej pewności (czytane 11.12.2026 wieczorem)

Kolejność według pewności modelu. Klucze przeczytanych wskazań: `results/d6_wave5_seen.json`.

### D6 #80. (drobne) Ustawa o wspieraniu nowych inwestycji art. 2 pkt 5 i 6: definicje kryteriów są zamienione; „kryteria jakościowe” odsyłają do przepisów wydanych na podstawie art. 14 ust. 3 pkt 3 (szczegółowe kryteria ilościowe), a „kryteria ilościowe” do pkt 2 (jakościowe)

- Tak od tekstu pierwotnego (DU/2018/1162), także w t.j. DU/2025/469. Skutek praktyczny mały, bo oba punkty
  wykonuje to samo rozporządzenie Rady Ministrów.

### D6 #81. Prawo pocztowe art. 37 ust. 4b: w stanach nadzwyczajnych i epidemii zawiesza się obowiązek pokwitowania odbioru przesyłki kurierskiej „wynikający z art. 3 pkt 19 lit. e”, a definicja przesyłki kurierskiej ma od 4.11.2022 tylko lit. a–d

- To samo odesłanie jest w zbiorczej pozycji D3 #36 (wykryte niezależnie przez D3).

- Ust. 4b dodała ustawa covidowa (DU/2020/695). Lit. e („uzyskanie pokwitowania odbioru”) usunęła DU/2022/2042,
  która nadała pkt 19 nowe brzmienie. Przepis o zawieszeniu odsyła od tej pory do nieistniejącej litery; obowiązku,
  który zawiesza, w definicji już nie ma.

### D6 #82. Ustawa o Prokuratorii Generalnej art. 82 ust. 2: asystent radcy musi spełniać „warunki, o których mowa w art. 54 ust. 1 pkt 1–3 i 5”, a art. 54 ust. 1 nie ma punktów (to zdanie o naborze); warunki są w art. 54 ust. 2

- Tak od tekstu pierwotnego (DU/2016/2261), także w t.j. DU/2024/1192.

### D6 #83. Ustawa o KAS art. 278c ust. 3: do kontroli agentów rozliczeniowych stosuje się m.in. „art. 97 ust. 4”, który jest uchylony; bliźniaczy art. 49aab ust. 3 w tym samym miejscu wyliczenia odsyła do art. 97a ust. 6

- Porównanie obu wyliczeń wskazuje, że chodziło o art. 97a ust. 6. Historii nowelizacji nie ustalaliśmy.

### D6 #84. (drobne) Ustawa o ewidencji ludności art. 44a ust. 6 pkt 17: wniosek o PESEL zawiera adnotację o wyniku „weryfikacji, o której mowa w ust. 20”, a ust. 20 wyłącza odwołanie od decyzji; weryfikację danych w rejestrze Straży Granicznej reguluje ust. 16

### D6 #85. Prawo geologiczne i górnicze art. 210 ust. 3: osoby z dawnymi kwalifikacjami mogą wykonywać czynności „o których mowa w art. 53 ust. 1 pkt 5 lit. a” (mierniczy), „pkt 6 lit. a” (geolog) itd., a art. 53 ust. 1 nie ma liter, mierniczy to dziś pkt 4, geolog pkt 5, geofizyk pkt 6

- Przepis dotyczy uprawnień wciąż wykonywanych. Którą nowelizacją przebudowano art. 53, nie ustaliliśmy
  (nowelizacja DU/2025/1023 go nie dotyka).

### D6 #86. (drobne) Ustawa o konsultantach w ochronie zdrowia art. 8a ust. 2: „Przepisy ust. 8b stosuje się odpowiednio”; art. 8a ma dwa ustępy, chodzi o art. 8b (zastępstwo konsultanta)

### D6 #87. (drobne) Ustawa o grach hazardowych art. 15 ust. 1g: minister zatwierdza „regulamin, o którym mowa w lit. 1d”; chodzi o ust. 1d

### D6 #88. (drobne) Ustawa o timeshare art. 12 pkt 1 i art. 17 ust. 1 pkt 3: przedsiębiorca informuje o prawie i terminie odstąpienia „zgodnie z przepisami art. 24 i art. 25”, a art. 24 dotyczy obowiązku zawiadomienia o zbyciu praw; odstąpienie reguluje rozdział 5 (art. 25 i nast.)

- Ustawa nie była nowelizowana, więc tak jest od tekstu pierwotnego (DU/2011/1370).

### D6 #89. Ustawa o Funduszu Dróg Samorządowych art. 36w ust. 4 i 5: dofinansowanie zadań powodziowych udziela się „na podstawie listy, o której mowa w ust. 1”, a ust. 1 dotyczy oceny wniosków; listę sporządza się na podstawie ust. 3 (podział w ust. 3b)

- Ust. 4a w tym samym artykule odsyła już poprawnie do „ust. 3b pkt 2”. Przepisy powodziowe z 2024/2025 r.
  (t.j. DU/2025/94); której nowelizacji to zawdzięczamy, nie ustalaliśmy.

### D6 #90. Ustawa o udzielaniu pomocy publicznej w celu ratowania lub restrukturyzacji przedsiębiorców art. 30 ust. 3 pkt 1 lit. a: przedsiębiorca przedkłada „plan restrukturyzacji, o którym mowa w art. 42 ust. 2”, a art. 42 ust. 2 dotyczy oznaczenia grupy kapitałowej we wniosku; plan restrukturyzacji to art. 42 ust. 6

- Brzmienie z t.j. DU/2026/113. Historii art. 42 (czy ustępy przesunięto) nie ustalaliśmy.

### D6 #91. (drobne) Ustawa o Funduszu Medycznym art. 6 ust. 7: zdanie wstępne obejmuje subfundusze „o których mowa w ust. 4 pkt 1–3”, a pkt 1 wyliczenia dotyczy subfunduszy „ust. 4 pkt 1, 2 i 5”

- Subfundusz z pkt 5 (infrastruktura na potrzeby obronne) dopisano później; pkt 1 uzupełniono, zdania wstępnego
  nie. Czy dysponent może zaciągać zobowiązania wieloletnie także dla subfunduszu obronnego, wynika z tekstu
  niejednoznacznie.

### D6 #92. Prawo pocztowe art. 126 ust. 1 pkt 8: kara pieniężna dla podmiotu, który „stosuje opłaty za usługi powszechne przekraczające maksymalne roczne poziomy tych opłat” oraz wyższych niż w cenniku objętym „zgodą” Prezesa UKE; mechanizm (decyzja z art. 55 i zgoda z art. 58) uchylono w 2022 r.

- Nowelizacja DU/2022/2042 uchyliła art. 55, 56 i 58 i zastąpiła je sprzeciwem Prezesa UKE (art. 57). W tej samej
  nowelizacji (pkt 24) zmieniono art. 126 ust. 1 pkt 2 i 14, a pkt 8 pozostawiono. Sankcja wisi na mechanizmie,
  którego od 4.11.2022 nie ma. Ta sama nowelizacja co w #81. Wskazanie Savanta; w rankingu Snap 1.3 miejsce 15.
- Dopisek 13.12 (kontrola cytatów, `results/quote_check.md`): bezpośredniej kary za stosowanie cennika mimo sprzeciwu nie ma, ale jest droga okrężna: cennik w zakresie sprzeciwu „nie wchodzi w życie” (art. 57 ust. 3), a Prezes UKE może decyzją z art. 125 ust. 1 nakazać usunięcie nieprawidłowości i ukarać za niewykonanie (art. 126 ust. 1 pkt 15). Martwa jest kara z pkt 8, nie cała kontrola cen.

### D6 #93. (drobne) Ustawa o udziale RP w SIS i VIS art. 16 ust. 2 pkt 1: minister ma dostęp „do wykazu zarejestrowanych przypadków, o których mowa w art. 27 ust. 1 pkt 10”, a rejestrowanie przypadków dostępu do danych to art. 27 ust. 1 pkt 9 (pkt 10 to współdziałanie z organami)

### D6 #94. (drobne) Ustawa deweloperska (ochrona praw nabywcy, DFG), załącznik (wzór prospektu), przypis 7: wysokość składki „zgodnie z art. 48 ust. 6”, stawkę określa akt „wydany na podstawie art. 48 ust. 8”; chodzi o art. 49 ust. 6 i art. 49 ust. 8 (art. 48 ust. 6 to koszty obsługi Funduszu, ust. 8 to przejście roszczeń)

- Urzędowy wzór, który deweloper wręcza nabywcy, odsyła do złych przepisów. Art. 81 pkt 1 ustawy (wcześniejsze
  wejście w życie art. 48 ust. 6) wskazuje, że numeracja jest taka od początku.

### D6 #95. (drobne) Ustawa o sejmowej komisji śledczej art. 19a ust. 4: poprawki do „projektu stanowiska, o którym mowa w ust. 1”, a ust. 1 dotyczy sprawozdania; projekt stanowiska przedkłada przewodniczący według ust. 3

### D6 #96. (drobne) Ustawa o bezpieczeństwie żywności i żywienia art. 41 ust. 3: uprawnienia klasyfikatorów grzybów i grzyboznawców „określają przepisy wydane na podstawie art. 44 pkt 4” (skup, przechowywanie, sprzedaż), a warunki uzyskiwania uprawnień to art. 44 pkt 6

### D6 #97. Ustawa o odpadach art. 236 ust. 3: „Do czasu wydania przepisów, o których mowa w art. 68 ust. 1”, sprzedawca odpadów i pośrednik w obrocie odpadami niebędący posiadaczami nie prowadzą ewidencji odpadów niebezpiecznych; art. 68 jest uchylony, więc warunek końca zwolnienia nie może się spełnić, a art. 66 ust. 3 nakłada na te same podmioty obowiązek tej ewidencji

- Wzory dokumentów ewidencji są dziś w załącznikach (art. 67 ust. 17–18, BDO). Czytany dosłownie przepis przejściowy
  zwalnia sprzedawców i pośredników bezterminowo, co przekreśla art. 66 ust. 3. Którą nowelizacją uchylono art. 68,
  nie ustaliliśmy (w ujednoliconym PDF nowelizacji DU/2018/1592 nie znaleźliśmy tego miejsca).

### D6 #98. (drobne) Ustawa o międzynarodowym przemieszczaniu odpadów art. 13 ust. 3: kopie „zezwolenia, o którym mowa w ust. 1”, a ust. 1 ustala tylko właściwość GIOŚ; zezwolenie wstępne udziela się według ust. 2

- Ustawa opiera się na rozporządzeniu 1013/2006, stosowanym do 21.05.2026 (zob. D8 #30).

### D6 #99. (drobne) Ustawa o czasie pracy kierowców art. 8 ust. 4: „Zastosowanie rozkładu czasu pracy, wskazanego w ust. 1” nie może naruszać prawa do odpoczynku; ust. 1 definiuje dobę, a rozkład (indywidualny, z różnymi godzinami rozpoczynania pracy) wprowadza ust. 2

### D6 #100. (drobne) Ustawa o wsparciu finansowym armatorów śródlądowych art. 10 ust. 4: „Negatywną opinię do wniosku o udzielenie kredytu preferencyjnego wydaje się”, gdy „nie jest zasadne przyznanie armatorowi umorzenia części kredytu”; cały art. 10 dotyczy opinii do wniosku o umorzenie (tak też ust. 1, 3 i 5)

### D6 #101. (drobne) Ustawa o wytwarzaniu i obrocie bronią art. 21 ust. 3: koncesja zawiera pouczenie o obowiązku „powiadomienia organu koncesyjnego o podjęciu działalności … w terminie 6 miesięcy”, a art. 27 ust. 1 każe działalność podjąć w 6 miesięcy (pkt 1), a zawiadomić o jej podjęciu w 14 dni (pkt 2; sankcja w art. 24 ust. 3 pkt 3)

- Ustawowo wymagane pouczenie łączy dwa obowiązki i podaje przedsiębiorcy zły termin zawiadomienia. Ta sama
  ustawa co w D8 #28.

### D6 #102. Ustawa o zawodzie tłumacza przysięgłego art. 27: sąd przesyła Ministrowi Sprawiedliwości odpis orzeczenia „o karze określonej w art. 21 ust. 2 pkt 4” „w celu skreślenia tłumacza przysięgłego z listy”; od 30.11.2015 pkt 4 to zawieszenie prawa wykonywania zawodu, a pozbawienie (podstawa skreślenia z art. 12 pkt 4) to pkt 5

- W tekście pierwotnym (DU/2004/2702) pkt 4 był pozbawieniem prawa wykonywania zawodu. Ustawa deregulacyjna
  DU/2015/1505 (art. 14, w życiu od 30.11.2015) wstawiła karę pieniężną jako pkt 3 i przesunęła numerację; poprawiła
  przy tym art. 23 ust. 1 pkt 2 („pkt 3–5”), a art. 27 zostawiła. Skutek dosłowny: obowiązek przesyłania dotyczy
  orzeczeń o zawieszeniu (które nie prowadzą do skreślenia), a nie orzeczeń o pozbawieniu prawa (które prowadzą).
  Wskazanie Savanta; w rankingu Snap 1.3 nisko (0,38).

### D6 #103. (drobne) Ustawa o nasiennictwie art. 44 ust. 4: akredytowane laboratoria oceniają materiał innego prowadzącego obrót „wskazanego w decyzji o udzieleniu akredytacji, o której mowa w art. 78 ust. 1”, a art. 78 ust. 1 dotyczy akredytacji kwalifikatorów i próbobiorców (wojewódzki inspektor); akredytacji laboratorium udziela Główny Inspektor według art. 78 ust. 2

### D6 #104. (drobne) Ustawa o ochronie danych osobowych przetwarzanych w związku z zapobieganiem i zwalczaniem przestępczości art. 46 ust. 6: o wyznaczeniu osoby zastępującej inspektora zawiadamia się Prezesa UODO „w trybie określonym w ust. 10”, a ust. 10 dotyczy zmian danych i odwołania inspektora; tryb zawiadomienia o wyznaczeniu (14 dni, postać elektroniczna, podpis) to ust. 9

### D6 #105. (drobne) Ustawa o bezpieczeństwie osób przebywających na obszarach wodnych art. 27 ust. 4: przy ponownym przekazaniu protokołu kontroli do podpisania „Przepis art. 23 stosuje się odpowiednio”, a art. 23 ustanawia nadzór ministra nad ratownictwem wodnym; o podpisaniu protokołu i zastrzeżeniach mówi art. 27 ust. 2

### D6 #106. (drobne) Ustawa o mikroorganizmach i organizmach genetycznie zmodyfikowanych art. 14a ust. 5: „W przypadku niewyrażenia opinii, o której mowa w ust. 4, w terminie tam wskazanym”; opinię zgłaszającego i 7-dniowy termin reguluje ust. 3, ust. 4 terminu nie zawiera

### D6 #107. (drobne) Ustawa o Radzie Fiskalnej (DU/2025/39) art. 5 ust. 1 pkt 1 lit. b: Minister Finansów stosuje się do ocen „zawartych w dokumentach, o których mowa w art. 4 pkt 5 lit. a oraz c”; art. 4 dzieli się na ustępy, chodzi o art. 4 ust. 1 pkt 5 (lit. a tego samego przepisu podaje to poprawnie)

### D6 #108. (drobne) Ustawa o transporcie kolejowym art. 22 ust. 6a: Prezes UTK przywraca zawieszoną licencję maszynisty, „jeżeli jej posiadacz uzyskał orzeczenie lekarskie, o którym mowa w ust. 5”; ust. 5 dotyczy wydania licencji na 10 lat według wzoru UE, a orzeczenie lekarskie (badania lekarskie i psychologiczne) reguluje ust. 2c

- Ust. 3 i 4 są uchylone, a ust. 5 ma dziś inną treść; historii zmian nie ustalaliśmy.

### D6 #109. (drobne) Ustawa o udziale RP w SIS i VIS art. 44: osoby z dostępem do KSI muszą być przeszkolone „w sposób określony w przepisach wydanych na podstawie art. 25 ust. 3”; art. 25 ust. 3 dotyczy nadawania uprawnień użytkownikom, a rozporządzenie o sposobie szkoleń wydaje się na podstawie art. 25 ust. 11

- Ta sama ustawa co #93.

### D6 #110. (drobne) Ustawa o realizowaniu usług społecznych przez centrum usług społecznych art. 15: centrum międzygminne lub metropolitalne może świadczyć usługi gminie „innej niż będąca stroną porozumienia, o którym mowa w art. 10 pkt 2 i 3”; art. 10 pkt 3 nie przewiduje żadnego porozumienia (to przekazanie usług przez miasto powyżej 100 tys. mieszkańców), porozumienie metropolitalne jest w pkt 4

- Art. 18 i art. 21 ust. 4 tej samej ustawy piszą o tym samym kręgu gmin poprawnie: „porozumienie, o którym mowa w art. 10 pkt 2 i 4”.
- Usterka jest w tekście pierwotnym (DU/2019/1818), art. 10 miał już wtedy obecną kolejność punktów.

### D6 #111. (drobne) Prawo komunikacji elektronicznej art. 270 ust. 3: w decyzji zmieniającej umowę o dostępie do multipleksu Prezes UKE może zmienić „umowę o dostępie lub decyzję, o której mowa w art. 182 ust. 1 i art. 188”; to decyzje w sporach o dostęp telekomunikacyjny (dział III rozdział 3), którego art. 264 do multipleksu wprost nie stosuje; decyzja multipleksowa to art. 269 ust. 1

- Art. 270 ust. 1 poprawnie wymienia „decyzję, o której mowa w art. 269 ust. 1”; ust. 3 wygląda na przeniesiony z art. 188.

### D6 #112. (drobne) Ustawa o substancjach zubożających warstwę ozonową oraz o niektórych fluorowanych gazach cieplarnianych art. 48 pkt 8: kara za niespełnienie wymogów kontroli szczelności „o których mowa w rozporządzeniu (WE) nr 1516/2007, w odniesieniu do stacjonarnych systemów ochrony przeciwpożarowej”; 1516/2007 dotyczy urządzeń chłodniczych, klimatyzacyjnych i pomp ciepła, systemy przeciwpożarowe to rozporządzenie 1497/2007 (tak ustawa przypisuje je w art. 2 ust. 4 pkt 2 i art. 45 ust. 3 pkt 1)

- Art. 48 pkt 7 wymienia 1516/2007 „z wyłączeniem stacjonarnych systemów ochrony przeciwpożarowej”, więc pkt 8 powinien mówić o 1497/2007.
- Oba rozporządzenia wykonawcze opierały się na uchylonym 842/2006; cała ustawa i tak stoi na uchylonych rozporządzeniach (D8 #10).

### D6 #113. (drobne) Ustawa o inwestycjach w zakresie budowy Muzeum Westerplatte art. 10 ust. 5: do zawiadomień o wszczęciu postępowania i doręczeń postanowień stosuje się ust. 1–3 „z wyłączeniem obowiązku zawiadamiania w drodze obwieszczenia w prasie lokalnej”; ust. 1 przewiduje obwieszczenie wyłącznie w prasie o zasięgu ogólnopolskim, więc wyłączenie trafia w obowiązek, którego nie ma, a obwieszczenie ogólnopolskie formalnie zostaje

- Zwrot pochodzi ze specustaw, w których obwieszczenie było w prasie lokalnej; tu go nie dostosowano.

### D6 #114. Ustawa o zasadach zarządzania mieniem państwowym art. 25 ust. 3 pkt 2 lit. b: do wniosku o opinię Rady do spraw spółek z udziałem Skarbu Państwa kandydat do rady nadzorczej dołącza dokument potwierdzający „spełnianie jednego z wymogów, o których mowa w art. 19 ust. 1 pkt 1 lit. a–j”; od 29.02.2020 art. 19 ust. 1 pkt 1 ma też lit. k (egzamin przed komisją ministra właściwego do spraw aktywów państwowych), dziś jedyną ścieżkę egzaminacyjną, i lista dokumentów jej nie obejmuje

- Lit. k dodał DU/2020/284 (art. 19 ust. 1 pkt 1, przy przejęciu nadzoru przez ministra aktywów państwowych); art. 25 ust. 3 w brzmieniu z DU/2019/492 nie został poprawiony. Inne odesłanie do „lit. a–j” w ustawie nie występuje.
- Skutek praktyczny zależy od Rady (może przyjmować dokument z lit. k mimo brzmienia); formalnie kandydat z egzaminem z lit. k nie ma dokumentu, który mieściłby się w wyliczeniu.

### D6 #115. (drobne) Ustawa o opodatkowaniu wyrównawczym jednostek składowych grup międzynarodowych i krajowych (DU/2024/1685) art. 16 ust. 3 pkt 6: skorygowane podatki kwalifikowane pomniejsza się o niezapłacony podatek bieżący „w ciągu 3 lat podatkowych od zakończenia roku podatkowego … zgodnie z art. 96 ust. 3”, a art. 96 ust. 3, do którego przepis odsyła, liczy ten sam termin w „3 latach kalendarzowych”

- Przy roku podatkowym innym niż kalendarzowy oba terminy kończą się w różnych dniach; który obowiązuje, tekst nie rozstrzyga. Brzmienia dyrektywy 2022/2523 nie porównywaliśmy.

### D6 #116. Ustawa o świadczeniach odszkodowawczych przysługujących w razie wypadku lub choroby pozostających w związku ze służbą art. 14 ust. 1 i art. 37 ust. 2–3: podwyższyć albo przyznać odszkodowanie w szczególnie uzasadnionym przypadku może (wśród innych organów) „Szef Kancelarii Sejmu”, ale wniosek w tej sprawie organ przedstawia „Marszałkowi Sejmu” i to Marszałek wydaje decyzję

- Dotyczy funkcjonariuszy Straży Marszałkowskiej; w pozostałych przepisach ustawy (art. 17, 18, 34 ust. 2 pkt 2b) organem jest Szef Kancelarii Sejmu.
- W brzmieniu z DU/2017/1321 oba przepisy wymieniały tylko PRM i dwóch ministrów; kiedy i jakim aktem dodano organy sejmowe, nie ustaliliśmy (wykaz zmian w ELI tego nie pokazuje).

### D6 #117. (drobne) Ustawa o kierujących pojazdami art. 115 ust. 1a: „Rejestr przedsiębiorców prowadzących ośrodek doskonalenia nauki jazdy jest prowadzony w systemie teleinformatycznym …”; w ustawie jest tylko „ośrodek doskonalenia techniki jazdy” (63 wystąpienia), a ust. 1 tego artykułu mówi o rejestrze przedsiębiorców prowadzących ośrodek doskonalenia techniki jazdy

- Przepis jeszcze nie obowiązuje: wejdzie w życie z dniem wdrożenia rozwiązań technicznych dla ewidencji i rejestrów (przypis 29 tekstu ujednoliconego), więc można go poprawić przed wejściem w życie.

### D6 #118. (drobne) Ustawa o lasach art. 21a ust. 2 i przepisy wprowadzające ustawę o zasadach zarządzania mieniem państwowym (DU/2016/2260) art. 121 pkt 1: to samo przedsiębiorstwo państwowe nazwano „Biuro Urządzania Lasu i Geodezji Leśnej z siedzibą w Warszawie” (brzmienie nadane art. 7 ustawy wprowadzającej, obowiązujące w ustawie o lasach) i „… z siedzibą w Sękocinie Starym” (art. 121 tej samej ustawy wprowadzającej)

- Wyłączenie ustawy o komercjalizacji w art. 21a ust. 2 identyfikuje przedsiębiorstwo przez siedzibę; faktycznej siedziby w KRS nie sprawdzaliśmy.

### D6 #119. (drobne) Ustawa o Sieci Badawczej Łukasiewicz art. 69 ust. 6: Prezes zamieszcza w BIP „roczną informację o umorzeniach … do końca miesiąca następującego po zakończeniu kwartału”; termin pochodzi z art. 34i ust. 6, gdzie informacja jest kwartalna, i dla informacji rocznej nie wyznacza jednoznacznego dnia

### D6 #120. (drobne) Ustawa o rejestracji i ochronie nazw pochodzenia, oznaczeń geograficznych oraz gwarantowanych tradycyjnych specjalności (DU/2023/588) art. 19 ust. 3: minister sprawdza wniosek o cofnięcie rejestracji „w terminie 14 dni od dnia otrzymania krajowego sprzeciwu”; w postępowaniu o cofnięcie rejestracji nie ma krajowego sprzeciwu, zdanie przeniesiono z art. 10 ust. 5 (ocena krajowego sprzeciwu) bez zmiany zdarzenia, od którego biegnie termin

- Usterka jest w tekście ogłoszonym (Dz. U. 2023 poz. 588); art. 19 ust. 5 każe stosować ust. 3 odpowiednio także po uzupełnieniu braków.
- Podobny ślad przenoszenia w tej samej ustawie: art. 10 ust. 6 każe przy brakach krajowego sprzeciwu wzywać do uzupełnienia „grupę”, choć sprzeciw wnosi „podmiot wnoszący krajowy sprzeciw” (art. 10 ust. 1–2), a nie grupa składająca wniosek.

### D6 #121. (drobne) Ustawa o obowiązkach przedsiębiorców w zakresie gospodarowania niektórymi odpadami oraz o opłacie produktowej art. 2 pkt 9: „opłata produktowa” to opłata wnoszona „w przypadku nieosiągnięcia wymaganego poziomu odzysku i recyklingu”, a art. 12 ust. 2 pkt 3 nalicza ją także za nieosiągnięcie poziomu zbierania (narzędzia połowowe zawierające tworzywa sztuczne, art. 8d ust. 3); definicji nie rozszerzono

### D6 #122. Ustawa o szczególnych rozwiązaniach w zakresie przeciwdziałania wspieraniu agresji na Ukrainę (DU/2022/835) art. 1 pkt 2 i art. 6 ust. 1 pkt 2: wobec osób z listy krajowej stosuje się środki z art. 2 i 9 rozporządzenia 269/2014 „z wyłączeniem art. 8, art. 12 i art. 16”, a kara pieniężna grozi temu, kto wobec osoby z tej listy „nie dopełniają obowiązku niezwłocznego przekazywania informacji, wymaganych na podstawie […] art. 7 ust. 1 lub art. 8 rozporządzenia 269/2014”

- Art. 8 rozporządzenia 269/2014 to właśnie obowiązek dostarczania informacji (o rachunkach i kwotach zamrożonych) właściwym organom (tekst PL z CELLAR, 32014R0269). Art. 7 ust. 1 (powiadomienie o zasileniu zamrożonego rachunku) też nie należy do środków wymienionych w art. 1 pkt 2.
- Kara odsyła więc do obowiązku, którego ustawa wobec listy krajowej wprost nie stosuje. Brzmienie jest takie od tekstu ogłoszonego (Dz. U. 2022 poz. 835). Dla rozporządzenia 765/2006 wyłączenia (art. 1fb, 1fc, 7) nie kolidują z obowiązkami z art. 4 ust. 2 i art. 5 objętymi karą.

### D6 #123. Ustawa o bezpieczeństwie morskim art. 127 ust. 2 pkt 3: kara pieniężna grozi armatorowi lub kapitanowi, który „nie przekazuje kapitanowi portu informacji dotyczących identyfikacji statku, portu przeznaczenia, przewidywanego czasu przybycia …”, a art. 87 ust. 1 nakłada obowiązek przekazania tych informacji „właściwemu dyrektorowi urzędu morskiego”

- W tekście pierwotnym (DU/2011/1368) art. 87 ust. 1 kazał przekazywać informację kapitanowi portu; późniejsza nowelizacja zmieniła adresata, przepisu karnego nie dostosowano. Aktu zmieniającego nie ustaliliśmy.
- Przy literalnym czytaniu kara nie obejmuje nieprzekazania informacji dyrektorowi urzędu morskiego, czyli naruszenia obowiązku, który dziś obowiązuje.

### D6 #124. (drobne) Ustawa o zawodzie fizjoterapeuty: skrót „CEM” występuje 58 razy (m.in. art. 49 ust. 5: opłata „na konto CEM” za PESFZ, art. 51 ust. 1, art. 58 ust. 1), a ustawa nigdzie go nie wprowadza ani nie rozwija; pełna nazwa „Centrum Egzaminów Medycznych” nie pada w tekście ani razu

- Skrót odpowiada jednostce z innych ustaw medycznych, więc sens jest odgadywalny; w tej ustawie brak jednak definicji, do której przepisy mogłyby się odwołać. Historii dodania rozdziału o specjalizacjach nie ustalaliśmy.

### D6 #125. (drobne) Ustawa o wsparciu rozwoju kompetencji cyfrowych nauczycieli (DU/2023/1369) art. 23 ust. 4: sprzedawca dołącza oświadczenie, że laptop jest fabrycznie nowy i „wyprodukowany nie wcześniej niż 9 miesięcy od dnia sprzedaży”; dosłownie oznacza to produkcję co najmniej 9 miesięcy po sprzedaży, czego nie da się spełnić; chodzi zapewne o „nie wcześniej niż 9 miesięcy przed dniem sprzedaży”

### D6 #126. (drobne) Ustawa o pomocy państwa skierowanej do armatorów jednostek pływających (DU/2025/1540) art. 8 ust. 2: kwota wsparcia zależy od objętości jednostki V w przedziałach „od 25 V do mniejszej niż 50 V” (pkt 3) i „powyżej 50 V” (pkt 4); dla jednostki o objętości równej dokładnie 50 V ustawa nie wyznacza kwoty

### D6 #127. (drobne) Ustawa o wspieraniu rodziców w aktywności zawodowej i wychowaniu małego dziecka „Aktywny rodzic” (DU/2024/858) art. 30 ust. 1 pkt 1 lit. b: we wniosku o świadczenie „aktywnie w domu” opiekun faktyczny podaje, czy osoba ubiegająca się o świadczenie „aktywni rodzice w pracy” pracuje za granicą; lit. a tego samego przepisu i pozostałe 8 wystąpień w art. 30 mówią poprawnie o świadczeniu „aktywnie w domu”

### D6 #128. (drobne) Ustawa o inwestycjach w zakresie budowy strzelnic realizowanych przez uczelnie (DU/2023/1906) art. 10 ust. 3: obwieszczenie i zawiadomienie o decyzji zawierają pouczenie o terminie „do wniesienia odwołania od decyzji o ustaleniu lokalizacji inwestycji”; ust. 1 dotyczy doręczenia „decyzji o zezwoleniu na realizację inwestycji” (68 wystąpień w ustawie), a „decyzji o ustaleniu lokalizacji inwestycji” ustawa nie zna (pozostałe dwa wystąpienia dotyczą decyzji z ustawy o planowaniu i gospodarki nieruchomościami)

- Dopisane 12.12 (trzydziesta pierwsza partia): ten sam art. 10 w ust. 1 nadaje obwieszczeniu „skutek doręczenia na dzień następujący po dniu obwieszczenia we właściwym urzędzie wojewódzkim”, a w ust. 2 uznaje to samo zawiadomienie „za dokonane po upływie 14 dni” od obwieszczenia (od tej daty ust. 3 liczy termin odwołania); dwa różne momenty doręczenia jednej czynności.

### D6 #129. (drobne) Ustawa o organizacji i trybie postępowania przed Trybunałem Konstytucyjnym art. 26 ust. 7, art. 28 ust. 2 i art. 30 ust. 2: Prezes Trybunału działa „po zasięgnięciu opinii Dyrektora Służby Prawnej Trybunału”; ustawa ustanawia tylko „Dyrektora Biura Służby Prawnej Trybunału” (art. 24 ust. 2 pkt 1, art. 25), a „Służby Prawnej” jako jednostki nie zna

- Czytaliśmy tekst ujednolicony z 2019 r.; późniejszych zmian tych przepisów nie sprawdzaliśmy.

### D6 #130. (drobne) Ustawa o przygotowaniu i realizacji inwestycji w zakresie elektrowni szczytowo-pompowych (DU/2023/1113) art. 15 ust. 4: inspektor nadzoru budowlanego przeprowadza obowiązkową kontrolę w 14 dni od wniosku o pozwolenie na użytkowanie, ale o jej terminie zawiadamia inwestora „w terminie 7 dni od dnia otrzymania wniosku o wydanie decyzji o ustaleniu lokalizacji inwestycji”, czyli od innego, dużo wcześniejszego wniosku

- Ten sam typ usterki co #120 i #128: zdanie przeniesione z innego przepisu bez zmiany zdarzenia, od którego biegnie termin.

### D6 #131. (drobne) Ustawa o grach hazardowych art. 36 pkt 4: wniosek o zezwolenie na salon gry bingo pieniężne lub zakłady wzajemne zawiera dane m.in. „osób mających sprawować zarząd nad kasynem gry”; brzmienie skopiowano z art. 35 pkt 4 (wniosek o koncesję na kasyno), w salonie bingo ani przy zakładach wzajemnych kasyna nie ma

### D6 #132. (drobne; osłabione po audycie 13.12) Ustawa o szczególnych rozwiązaniach służących ochronie odbiorców paliw gazowych (DU/2022/202) art. 20 ust. 1–2: „maksymalny łączny limit wydatków Funduszu Wypłaty Różnicy Ceny” wynosi 10 000 000 000 zł, a limity roczne z ust. 2 to 10 mld zł (2022) + 2 mld zł (2023) + 1 mld zł (2024) = 13 mld zł; od tekstu ogłoszonego (Dz. U. 2022 poz. 202) bez zmian

- Pierwotnie: „jedna z kwot jest błędna”. Po audycie (Fable, Gemini, GPT, 13.12.2026) wycofane: limity są pułapami, nie przydziałami, i mogą obowiązywać łącznie (np. 7 + 2 + 1 mld zł mieści się we wszystkich). Sprzeczności nie ma.
- Zostaje drobna uwaga: mechanizm korygujący (ust. 3) i monitorowanie przez Zarządcę Rozliczeń (ust. 4–5) dotyczą tylko limitów rocznych z ust. 2; nikt nie ma narzędzia do pilnowania łącznego limitu z ust. 1. Limity dotyczyły lat 2022–2024.

### D6 #133. (drobne) Ustawa o zawodach lekarza i lekarza dentysty art. 19ia: dwie kolejne jednostki oznaczono jako „2.” (uprawnienia zespołu kontrolnego oraz „Do kontroli, o której mowa w ust. 1, stosuje się art. 19i ust. 3–9”), po nich są ust. 3 i 4; tak w tekście ogłoszonym nowelizacji DU/2020/2345 (od 1.01.2021)

### D6 #134. (drobne) Ustawa o udzielaniu pomocy publicznej w celu ratowania lub restrukturyzacji przedsiębiorców art. 5 ust. 1: „Pomoc może być udzielana, jeżeli: 1) przedsiębiorca … nie otrzymał tej pomocy; 2) od dnia otrzymania pomocy upłynęło co najmniej 10 lat; 3) od dnia otrzymania pomocy nie upłynęło co najmniej 10 lat”; wyliczenie bez spójnika „albo”, a pkt 2 i 3 wzajemnie się wykluczają (przy czytaniu łącznym warunek jest niespełnialny, przy alternatywnym zawsze spełniony)

- Sens wynika z ust. 3, który ogranicza przypadki z pkt 3 (zasada „jednorazowości” z wytycznych UE); brzmienie takie od tekstu ogłoszonego (Dz. U. 2020 poz. 1298).

### D6 #135. (drobne) Ustawa o finansowym wspieraniu produkcji audiowizualnej (DU/2019/50) art. 20 ust. 5 i 5a: w przypadku z ust. 3 (wezwanie do zmodyfikowanego kosztorysu) 28-dniowy termin z ust. 1 biegnie według ust. 5 „od dnia złożenia przez wnioskodawcę zmodyfikowanego kosztorysu”, a według dodanego ust. 5a „od dnia złożenia przez wnioskodawcę prawidłowo sporządzonych dokumentów”; dwa przepisy o tym samym przypadku z różnym zdarzeniem początkowym

- Ust. 5a dodała ustawa DU/2020/568 (od 31.03.2020), która jednocześnie zmieniła ust. 3, ale ust. 5 zostawiła. Nowelizacja DU/2026/1522 (od 1.01.2027) zmienia ust. 1, 3, 4 i 6–8, a ust. 5 i 5a pozostawia. W praktyce oba zdarzenia mogą się pokrywać, stąd „drobne”.

### D6 #136. (drobne) Ustawa o pracowniczych programach emerytalnych art. 40 ust. 2 pkt 7: likwidacja programu może nastąpić w przypadku „nieprzystąpienia do programu osoby uprawnionej przez okres co najmniej 12 miesięcy od dnia jego utworzenia”; „osoba uprawniona” to według art. 2 pkt 12 osoba, która otrzyma środki po śmierci uczestnika, a pracownika, który może przystąpić do programu, ustawa nazywa „potencjalnym uczestnikiem” (art. 2 pkt 11a)

- Pkt 7 dodała ustawa DU/2022/904 (od 1.07.2022) w tym brzmieniu. Sens (nikt z uprawnionych do przystąpienia nie przystąpił) da się odtworzyć, ale zdefiniowany termin wskazuje inną grupę osób.

### D6 #137. (drobne) Ustawa o medycynie laboratoryjnej (DU/2022/2280) art. 105 ust. 5, art. 128 ust. 3 pkt 1 i 3, art. 134 pkt 2, art. 141: w postępowaniu w przedmiocie odpowiedzialności zawodowej diagnostów ustawa mówi o „sądzie dyscyplinarnym”, „postępowaniu dyscyplinarnym” i „odpowiedzialności dyscyplinarnej”, choć ustanawia tylko „sąd diagnostów laboratoryjnych” i „odpowiedzialność zawodową” (art. 100); w art. 101 „postępowanie dyscyplinarne” oznacza przy tym inne postępowanie, prowadzone w jednostce, w której diagnosta pracuje

### D6 #138. (drobne) Ustawa o nadzorze makroostrożnościowym nad systemem finansowym (DU/2015/1513) art. 51 ust. 2 i 4a: przy wskaźniku bufora ryzyka systemowego do 3 % powiadomienie ESRB przekazuje się „nie później niż miesiąc przed dniem określenia tego wskaźnika” (ust. 2), a dodany ust. 4a każe każde powiadomienie z ust. 1 pkt 1 wysłać „nie później niż 3 miesiące” przed tym dniem; ust. 2 stał się martwy

- Ust. 4a dodała ustawa DU/2025/146 (od 5.02.2025), która w tym samym art. 51 uchyliła ust. 3, zmieniła ust. 4 i 5, dodała ust. 6a odsyłający do progu z ust. 2, ale samego ust. 2 nie dostosowała. Sprzeczności w skutkach nie ma (dotrzymanie 3 miesięcy spełnia też ust. 2), jest niespójność.

### D6 #139. (drobne) Prawo o ustroju sądów powszechnych art. 100 § 2 i art. 200 § 2: uposażenie sędziego w stanie spoczynku liczy się od wynagrodzenia zasadniczego i „dodatku za wysługę lat”, a ustawa ustanawia tylko „dodatek za długoletnią pracę” (art. 91 § 7, 10 użyć); dwie nazwy jednego składnika, w tym w przepisie o wysokości uposażenia

- Historii brzmienia nie ustaliliśmy (tekst ogłoszony z 2001 r. w pamięci podręcznej to skan bez warstwy tekstowej).
- Orzecznictwo (sprawdzone 12.12.2026): Sąd Rejonowy dla Wrocławia-Śródmieścia (23.01.2026, IV P 899/25) cytuje art. 91 § 7
  („dodatek za długoletnią pracę”) i art. 100 § 2 („dodatku za wysługę lat”) obok siebie, bez komentarza; w tym samym
  art. 100 SN (II PK 70/12, za uchwałą I PZP 3/10) wytknął inną niekonsekwencję: „na ostatnio zajmowanym stanowisku”
  (§ 2) wobec „na stanowisku sędziego” (§ 5 i 8).

### D6 #140. (drobne) Ustawa o nasiennictwie art. 32 ust. 2 pkt 2 i ust. 3 pkt 2 wobec ust. 6: dyrektor COBORU odmawia wpisu odmiany regionalnej albo amatorskiej, jeżeli „zachowujący odmianę nie uiścił opłaty za badania OWT; do opłaty za badania OWT stosuje się art. 24 ust. 1”, a ust. 6 stanowi, że dla tych odmian „nie pobiera się opłat za czynności, o których mowa w art. 24 ust. 1 i 2” (art. 24 ust. 1 obejmuje opłatę za badania OWT)

- Ust. 6 dodała ustawa DU/2016/2246 (od 1.01.2017), która w tym samym art. 32 zmieniła ust. 4 i 5, a przesłanek odmowy z ust. 2 pkt 2 i ust. 3 pkt 2 nie uchyliła; od tego czasu są martwe.

### D6 #141. (drobne) Ustawa o tachografach art. 31: technik warsztatu co najmniej raz na 2 lata składa Prezesowi GUM „oświadczenia, o których mowa w art. 28 ust. 3 pkt 1 i 2”; art. 28 ust. 3 pkt 1 to oświadczenia z art. 11 ust. 2 pkt 3 lit. a i b, a pkt 2 to zaświadczenie o ukończeniu podstawowego szkolenia, które nie jest oświadczeniem i którego ponawianie co 2 lata nie ma sensu (szkolenia okresowe co 4 lata reguluje art. 32)

- Tak od tekstu ogłoszonego (Dz. U. 2018 poz. 1480). Najpewniej miało być „art. 11 ust. 2 pkt 3 lit. a i b” albo „art. 28 ust. 3 pkt 1”.

### D6 #142. Ustawa o publicznym transporcie zbiorowym art. 81 i art. 81a ust. 1: dwa obowiązujące przepisy o tej samej treści, „Przewoźnik lub operator publicznego transportu zbiorowego wykonujący przewozy w transporcie kolejowym stosuje kasy rejestrujące, o których mowa w art. 57 ust. 1”, z różnymi datami: „od dnia 1 stycznia 2026 r.” (art. 81) i „od dnia 1 kwietnia 2027 r.” (art. 81a)

- Art. 81a dodała jednoartykułowa ustawa z 27.02.2026 (DU/2026/475, ogłoszona 7.04.2026, „z mocą od dnia 1 stycznia 2026 r.”), która art. 81 (brzmienie z DU/2023/1720) nie uchyliła ani nie zmieniła. Zamiar przesunięcia terminu jest czytelny, ale w tekście są dwie sprzeczne daty.

### D6 #143. (drobne) Ustawa o bonie ciepłowniczym (DU/2025/1302) art. 19 ust. 1: limit wydatków „w latach 2026–2036 wynosi 889 400 000 zł, w tym:” i wyliczenie kończy się na „10) w 2035 r. – 0 zł”; roku 2036 brak (suma pozycji 2026–2035 zgadza się z kwotą łączną); tak od tekstu ogłoszonego

### D6 #144. (drobne) Ustawa o wyposażeniu morskim art. 21 ust. 2: kara dla producenta, „który nie dopełnia obowiązków w zakresie dołączania do tego wyposażenia morskiego: 1) informacji umożliwiających jego identyfikację, 2) informacji umożliwiających identyfikację wyposażenia morskiego”; oba punkty mówią to samo (obowiązki producenta odróżniają dołączanie informacji od umieszczania ich na wyposażeniu), historii brzmienia nie sprawdzaliśmy

### D6 #145. Ustawa o prawach konsumenta art. 15 ust. 3 wobec art. 21 ust. 2 i art. 36 pkt 1 lit. b: przy umowie zawartej poza lokalem przedsiębiorstwa żądanie rozpoczęcia świadczenia przed upływem terminu odstąpienia obejmuje tylko usługi, wodę i energię cieplną, a przy umowie na odległość (art. 21 ust. 2) także gaz i energię elektryczną; art. 36 pkt 1 lit. b przy gazie i energii elektrycznej odsyła do żądania „zgodnie z art. 15 ust. 3 i art. 21 ust. 2”

- Oba ustępy otrzymały obecne brzmienie w tej samej ustawie DU/2022/2581 (od 1.01.2023). Dyrektywa 2011/83/UE (art. 7 ust. 3 i art. 8 ust. 8) przewiduje takie żądanie dla obu rodzajów umów i obejmuje gaz i energię elektryczną; dla umów poza lokalem o dostawę gazu lub prądu polski tekst go nie przewiduje.

### D6 #146. Ustawa o ochronie zabytków i opiece nad zabytkami art. 118 ust. 1: wykroczenie popełnia, „kto bez pozwolenia umieszcza na zabytku wpisanym do rejestru: urządzenie techniczne, tablicę reklamową lub urządzenie reklamowe […] lub napis”, a od 3.06.2026 takie umieszczenie wymaga tylko zgłoszenia wojewódzkiemu konserwatorowi (art. 36aa ust. 1 pkt 4); pozwolenie jest potrzebne jedynie wtedy, gdy konserwator nałoży ten obowiązek w sprzeciwie (art. 36aa ust. 10)

- Ustawa DU/2025/1673 (od 3.06.2026) uchyliła art. 36 ust. 1 pkt 9–11 i dodała art. 36aa, który objął te działania zgłoszeniem, a art. 118 nie zmieniła (wcześniejszego brzmienia pkt 9–11 nie czytaliśmy). Wykroczenie dotyczy więc wymogu, który w zasadzie nie istnieje; umieszczenie bez zgłoszenia dosłownie pod art. 118 nie podpada.
- Dopisek 13.12 (kontrola cytatów, `results/quote_check.md`): (1) gdy konserwator w sprzeciwie nałoży obowiązek pozwolenia (art. 36aa ust. 10), pozwolenie staje się wymagane i art. 118 znów działa; „mimo sprzeciwu” trzeba więc rozdzielić. (2) Nowa kara pieniężna z art. 107da (500–50 000 zł) obejmuje tylko roboty budowlane w otoczeniu zabytku (art. 36aa ust. 1 pkt 1), nie reklamy z pkt 4. (3) „Bezkarne” to za dużo: konserwator może wstrzymać działania prowadzone bez zgłoszenia i nakazać przywrócenie stanu (art. 43 ust. 1a, art. 45 ust. 4). Brakuje wykroczenia, nie reakcji państwa.

### D6 #147. (drobne) Ustawa o Służbie Więziennej art. 208f ust. 1: świadczenie motywacyjne przysługuje po osiągnięciu „1) 25 lat służby, ale niewięcej niż 28 lat i 6 miesięcy – w wysokości 1500 zł miesięcznie, albo 2) 28 lat i 6 miesięcy służby – w wysokości 2500 zł miesięcznie”; przy dokładnie 28 latach i 6 miesiącach spełnione są oba punkty (ten sam typ co luka przy 50 V w #126)

- Dopisane 12.12 (trzydziesta czwarta partia): to samo brzmienie z tym samym nakładaniem się progów mają ustawa o Służbie Ochrony Państwa art. 172b ust. 1, ustawa o służbie funkcjonariuszy SKW i SWW art. 83b ust. 1 oraz ustawa o CBA art. 99b ust. 1. Przegląd całego korpusu (grep, 12.12) dodał: Straż Graniczna art. 117d, Państwowa Straż Pożarna art. 97e, ABW i AW art. 125a, KAS art. 226b; w ustawie z 26.01.2023 o świadczeniu za długoletnią służbę (DU/2023/347) to samo brzmienie dodano też do ustawy o Straży Marszałkowskiej. Razem co najmniej 10 ustaw o służbach; tekstu ustawy o Policji w korpusie nie mamy; wzorzec powielony w ustawach o służbach mundurowych.

### D6 #148. (drobne) Ustawa o gospodarce nieruchomościami art. 68 ust. 1 pkt 11 wobec art. 67 ust. 4: bonifikatę udziela się „od ceny ustalonej zgodnie z art. 67 ust. 3”, m.in. przy sprzedaży „podmiotom, o których mowa w art. 61 ust. 1” (przedstawicielstwa dyplomatyczne i urzędy konsularne), a art. 67 ust. 4 stanowi, że „przepisów ust. 2–3a nie stosuje się przy zbyciu nieruchomości na rzecz podmiotów, o których mowa w art. 61 ust. 1”; dla tych podmiotów nie ma ceny, od której bonifikata miałaby być liczona (historii obu brzmień nie ustaliliśmy)

### D6 #149. (drobne) Ustawa o wspieraniu rozwoju usług i sieci telekomunikacyjnych art. 29k ust. 1: dane do SIDUSIS aktualizuje się do 10. dnia kolejnego miesiąca m.in. przy dostępie „w niewięcej niż 50 000 punktach adresowych”, albo w każdy piątek przy dostępie „w niemniej niż 50 000 punktach adresowych”; podmiot z dokładnie 50 000 punktów spełnia oba warianty

- Brzmienie z ustawy DU/2022/2164 (od 22.10.2022).

### D6 #150. (drobne) Ustawa o likwidacji delegatur terenowych ministra właściwego do spraw Skarbu Państwa (DU/2012/459) art. 7 i 9: dyrektorzy delegatur przekazują wojewodzie dokumentację „do dnia 30 kwietnia 2012 r.”, a art. 9 stanowi, że art. 7 „wchodzi w życie po upływie 14 dni od dnia ogłoszenia”; ustawę ogłoszono 27.04.2012, więc obowiązek wygasł, zanim przepis go ustanawiający wszedł w życie

### D6 #151. (drobne) Ustawa o charakterystyce energetycznej budynków (DU/2014/1200) art. 46 i 52: właściciele i zarządcy przekazują kopie świadectw „w terminie 3 miesięcy od dnia ogłoszenia niniejszej ustawy” (ogłoszona 8.09.2014), a art. 46 nie jest wśród wyjątków z art. 52 i wszedł w życie po 6 miesiącach od ogłoszenia; termin upłynął przed wejściem przepisu w życie

### D6 #152. (drobne) Ustawa o kuratorach sądowych art. 106 ust. 4: „Rada Ministrów określi mnożniki wynagrodzenia zasadniczego kuratorów na podstawie art. 14 ust. 7”, a art. 14 ust. 7 upoważnia do tego Ministra Sprawiedliwości w drodze rozporządzenia; przepis przejściowy wskazuje inny organ niż przepis, na który się powołuje (historii brzmienia art. 14 ust. 7 nie sprawdzaliśmy)

### D6 #153. (drobne) Ustawa o świadczeniu wspierającym (DU/2023/1429) art. 70 ust. 1: limit wydatków „w latach 2023–2033” wynosi 2140,79 mln zł, a oba wyliczenia (część 44 i część 85) kończą się na 2032 r.; suma pozycji 2023–2032 (27,60 + 2113,19 mln zł) równa się kwocie łącznej, roku 2033 brak (ten sam typ co #143)

### Słabsze i odrzucone (fala 5, niższa pewność)

- Odesłania do ustępów uchylonych, bez skutku albo dla spraw dawnych: ustawa o refundacji art. 53 ust. 7
  (przedawnienie kary z ust. 2a), ustawa o PNR art. 56 pkt 1 (art. 53 ust. 2), ustawa o pieczy zastępczej art. 99
  ust. 1 (art. 97 ust. 2, uchylony w 2015 r.).
- Przepisy przejściowe i jednorazowe: NAWA art. 46 (pierwszy skład Rady, nieistniejący pkt 10), ustawa
  DU/2011/1367 art. 129 (umowy na blankiety z art. 29), Polska Agencja Antydopingowa art. 58 ust. 2 (pierwszy skład).
- Druga partia (przepisy przejściowe lub wygasłe, odesłania historycznie poprawne): publiczny transport zbiorowy
  art. 80 (rekompensata do 31.12.2025 z „art. 56 ust. 1”), DU/2011/168 art. 73 (maks. 2 lata), DU/2017/624 art. 53,
  Sieć Badawcza Łukasiewicz art. 117 ust. 2 (powinno być art. 105 ust. 3; statut w 6 miesięcy od przekształcenia),
  DU/2011/887 art. 248 (pierwsza waloryzacja), ZSK art. 104 ust. 5 (okres pięcioletni), kierujący pojazdami art. 139
  pkt 2a i 3 (wejście w życie, brzmienie pierwotne).
- Odrzucone: ustawa o CPK (DU/2018/1089) art. 31b ust. 1 („wniosek, o którym mowa w art. 31a ust. 2”,
  zrozumiałe), morskie farmy wiatrowe art. 18 ust. 3 (decyzja KE wymieniona w art. 39 ust. 1, odesłanie poprawne).
- Paczka 100 (ustawa o systemach sztucznej inteligencji DU/2026/1003, podatek od OKI DU/2026/1098), odrzucone:
  AI art. 107 ust. 9 (trzy kwalifikacje ulgi jako pomocy publicznej to alternatywy, jak w innych ustawach, tylko bez
  „w zależności od”; najwyżej redakcja), AI art. 63 ust. 4 wobec art. 60 ust. 3 (7 dni dla postępowania w sprawie
  ryzyka to przepis szczególny), OKI art. 23 ust. 2 i 4 (ust. 4 koryguje wpłaty dnia, by nie liczyć ich podwójnie;
  celowe).
- Trzecia partia (kolejność wg Snap 1.3, 14 wskazań, 11.12 wieczorem), słabsze: Prawo pocztowe art. 125a („operator” w
  innym znaczeniu niż w reszcie ustawy, ale z definicją na miejscu), ochrona roślin art. 46 ust. 5 („2031/2016” zamiast
  2016/2031, literówka), praca na statkach rybackich art. 55 ust. 4 (nazwa rozdziału 3 przy numerze rozdziału 5;
  wyjątek art. 31 ust. 3 z rozdziału 5 przesądza sens), KAS art. 1 ust. 4 (wyliczenie obejmuje uchylony art. 36
  ust. 1 pkt 7, bez skutku). Odrzucone: CPK art. 61 ust. 6 („art. 4” to art. 47 z odnośnikiem 3, artefakt tekstu),
  wyścigi konne art. 19 (zakaz wykonywania działalności regulowanej daje Prawo przedsiębiorców), mniejszości art. 12
  ust. 8 (ust. 7 pkt 1 rzeczywiście wymienia ustawę o samorządzie gminnym), Komisja ds. pedofilii art. 19a ust. 3
  wobec art. 13 ust. 2a (przepis szczególny), czas pracy kierowców art. 11 ust. 2 wobec art. 31e (rozdział 4a
  szczególny).
- Czwarta partia (wg Snap), słabsze: ustawa o substancjach hormonalnych (DU/2004/625) art. 64 ust. 2 pkt 1 („podawano
  zgodnie z art. 65 lub 67”, a art. 67 jest zakazem; prawdopodobnie chodziło o inny wyjątek, skutek niejasny),
  ustawa covidowa art. 31zc ust. 1 („kredytodawca, o którym mowa w art. 8d–8f”, artykuły wygasłe; przepis dla umów
  z okresu pandemii). Odrzucone: ustawa o działalności kosmicznej art. 19 ust. 1 pkt 1 wobec ust. 3 (obowiązek
  informacji i brak potrzeby zmiany zezwolenia nie wykluczają się).
- Piąta partia (wg Snap), słabsze: ustawa o emeryturach czerwcowych (DU/2025/1169) art. 2 ust. 3 („emerytura, o której
  mowa w art. 1 pkt 2 lub 3”, choć w pkt 3 zmarły emerytury nie miał; sens hipotetycznej emerytury wynika z „ustalona
  w sposób określony w ust. 1 i 2”). Odrzucone: doręczenia elektroniczne art. 9 ust. 2 (pkt 1–7 obejmuje uchylony
  pkt 7, a pkt 8–9 to podmioty, do których wyłączenie i tak nie pasuje).
- Szósta partia (wg Snap, miejsca ok. 12–26), bez potwierdzeń; słabsze: zawód farmaceuty art. 32 ust. 2 (karta opieki
  przy farmacji klinicznej „dla usług z art. 4 ust. 3 pkt 4”, czyli porad; możliwe, ale niejasne), nawozy art. 3 ust. 1
  pkt 2 (zanieczyszczenia wapna przypisane rozporządzeniu z art. 12 pkt 5, a określa je art. 10 pkt 5; zdanie da się
  czytać poprawnie), koła gospodyń wiejskich, wzorcowy statut § 16 ust. 3 (majątek po likwidacji dla członków; art. 27
  ust. 5 dopuszcza ustalenie w statucie, spór merytoryczny, nie wada techniczna).
- Siódma partia (11.12 ok. 22:50), słabsze: Sieć Badawcza Łukasiewicz art. 25 ust. 1 pkt 5 (sprawozdanie finansowe
  z terminem „z art. 24 ust. 3 pkt 2 lit. c”, a to sprawozdanie z działalności; lit. d ma ten sam termin 31 marca,
  więc bez skutku).
  Odrzucone: samorząd pielęgniarek i położnych art. 48 ust. 6 wobec ust. 8 (ust. 8 czytany z ust. 7, zażalenie na
  postanowienie Naczelnego Rzecznika).
- Ósma partia (11.12 ok. 23:45), słabsze: Sieć Badawcza Łukasiewicz art. 34e ust. 3 (Prezes rozszerza „katalog, o którym
  mowa w ust. 1, o dodatkowe kryteria oceny”, a kryteria są w ust. 2; ust. 1 to otwarta lista czynników, sens jasny).
  Rezerwy strategiczne art. 28e ust. 3 pkt 2 („umowę, o której mowa w art. 28b ust. 2”; ust. 2 tylko wspomina umowę
  z ust. 1 pkt 1, sens jasny).
- Dziewiąta partia (12.12 ok. 0:40), słabsze: PPK art. 142 (przepis przejściowy przypisuje art. 64 ust. 2 wymóg
  „dodatniej stopy zwrotu w ciągu kolejnych 12 miesięcy”, którego art. 64 ust. 2 nie zawierał nawet w tekście
  pierwotnym; po latach działania PPK bez praktycznego znaczenia), ustawa wprowadzająca Prawo oświatowe art. 132
  (przekształcanie gimnazjów do 2019 r., wykonane). Odrzucone: gry hazardowe art. 6a ust. 1 pkt 2 lit. d (system
  audiowizyjny „o którym mowa w art. 15b ust. 1” wskazuje rodzaj systemu, nie adresata obowiązku).
  Odrzucone też: BFG art. 222 ust. 8 („zobowiązania, o których mowa w ust. 4” to zobowiązania podmiotu, który nie może
  wykonać obowiązku z ust. 1; odpowiada art. 55 ust. 2 BRRD), działalność ubezpieczeniowa art. 270 ust. 1 pkt 1 lit. b
  („wymóg stosowania modelu wewnętrznego zgodnie z art. 257” to właśnie treść art. 257).
- Dziesiąta partia (12.12 ok. 1:15), słabsze: diagnostyka laboratoryjna art. 160 ust. 1 i 3 („rejestr, o którym
  mowa w art. 11 pkt 14”, brak „ust. 1”; przepis przejściowy wykonany), Prawo geologiczne i górnicze art. 224
  (rozporządzenia zachowane do aktów z uchylonych art. 14 ust. 4 i art. 35 ust. 4; klasa D7), rejestr zastrzeżeń
  PESEL art. 23c ust. 2 (weryfikacja numeru „w rejestrze zastrzeżeń” zamiast w rejestrze PESEL; można czytać jako
  kontrolę podwójnego zastrzeżenia), specustawa ukraińska art. 55a (odsyła do uchylonego art. 1 ust. 1; termin
  31.08.2026 minął), wprowadzająca Prawo oświatowe art. 133 ust. 2 (gimnazja, wykonane), NPR 2004 art. 49 ust. 4
  (wygasłe). Odrzucone: ubezpieczenia obowiązkowe art. 95 („przepisy rozdziału” w obrębie rozdziału), przepisy o
  wejściu w życie odsyłające do uchylonych jednostek (DU/2016/1948 art. 260, DU/2023/1972 art. 108), ustawa
  zmieniająca DU/2016/2260 art. 19 (dwa wskazania), COVID art. 15zzzzzx (osoba właściwa występuje w ust. 5),
  ceny energii DU/2024/859 art. 38a ust. 8 pkt 2 (ust. 1 opisuje dane przedsiębiorcy).
- Jedenasta partia (12.12 ok. 1:45), słabsze: zdrowie zwierząt (DU/2025/1795) art. 32 ust. 2 (wypowiedzenie
  dzierżawy obwodu łowieckiego także za nakaz z art. 28 ust. 4 pkt 25, „utrzymywanie zwierząt”, który nie dotyczy
  dzierżawcy; odpowiednika w art. 27 ust. 2 nie wymieniono; intencji nie ustaliliśmy), WPR-płatności (DU/2015/1130)
  art. 26 ust. 2 (art. 7 ust. 2 był delegacją w tekście pierwotnym, później zmieniony; przepis przejściowy),
  kogeneracja (DU/2019/42) art. 105 ust. 3 (uchylony art. 85 ust. 4; gwarancje sprzed 2019 r.), Prawo upadłościowe
  art. 167 ust. 4 (zwrot „stosuje się odpowiednio” przy nadwyżce wynagrodzenia nad zaliczkami; da się czytać jako
  wypłatę różnicy), piecza zastępcza art. 191 ust. 14 (kwoty z art. 92 ust. 10). Odrzucone: przepis o wejściu w
  życie DU/2022/1079 art. 146, przepisy wprowadzające PKE art. 6 pkt 5 (urządzenia pokładowe EETS to urządzenia
  radiowe, dział VI PKE jest właściwy), odwrócony kredyt hipoteczny art. 28 ust. 2 (dla kuratorów zostaje depozyt
  sądowy), specustawa ukraińska art. 42h, art. 47 ust. 2 pkt 1 DU/2016/1579 (przedział obejmujący uchylony punkt),
  zgłoszenie DU/2014/498 art. 12 ust. 3, Inspekcja Handlowa art. 42 (przejęcie laboratoriów w 2001 r.) i art. 35
  (wzór protokołu „rozprawy”, pozostałość dawnej procedury), przepisy wprowadzające KPW art. 11 („odpowiednio”).
- Dwunasta partia (12.12 ok. 2:20, koniec odesłań), słabsze: refundacja art. 68 ust. 3 (pierwszy wykaz na
  1.01.2012 przypisuje kategorie „w przypadku, o którym mowa w ust. 1 pkt 1–4”, a ust. 1 nie ma punktów; tekstu
  pierwotnego nie sprawdzaliśmy), system informacji w ochronie zdrowia art. 53 ust. 2 i 4 (uchylone art. 19 ust. 3,
  4 i 9; przepis przejściowy z 2011 r.), służba zagraniczna art. 85 (nieistniejące art. 51 ust. 3a–3b) i art. 85a
  pkt 2 (uchylony art. 53; okres do 2024 r.), zawód psychologa (DU/2026/187) art. 94 ust. 2–3 („zakaz wykonywania
  opieki, o której mowa w art. 17 ust. 1”, a art. 17 mówi o współpracy z opiekunem; sens czytelny), DU/2023/2768
  art. 1 i art. 5 pkt 1 (ten sam dzień, wykonane). Odrzucone: CMKP art. 6b ust. 7 (wymóg z art. 20 ust. 1 pkt 7
  PSWN, wiek, dotyczy chwili powołania), specustawa ukraińska art. 50c ust. 10–11 (wsparcie otrzymane w 2025 r. na
  podstawie uchylonego art. 50 ust. 6a, przypis to wyjaśnia), przedziały obejmujące uchylone jednostki
  (DU/2023/412 art. 147a ust. 11, DU/2016/64 art. 104 ust. 6, DU/2014/827 art. 39 ust. 2), DU/2015/1223 art. 135
  (przejściowy), przepis o wejściu w życie DU/2015/978 art. 456.
- Trzynasta partia (12.12 ok. 3:00, pierwsze kolizje/liczby/pojęcia wg rankingu Snap), słabsze: programy
  modernizacji służb (DU/2021/2448) załącznik nr 5 („Szkoła Wyższa Wymiaru Sprawiedliwości”; DU/2023/1053 zmienił
  nazwę na Akademię i poprawił art. 8 i 9, załącznika nie; program do 2025 r.) oraz kwoty 2025 r. w art. 10 ust. 1
  pkt 4 i art. 31 ust. 2 pkt 4 (różnica może wynikać ze skutków trwałych ujętych w limicie), Sieć Badawcza
  Łukasiewicz art. 16 ust. 2 pkt 3 („dyrektorzy” zdefiniowani jako członkowie Kolegium Doradców). Odrzucone:
  PIP art. 14b ust. 8 (odwołanie do sądu pracy jako lex specialis), zarząd sukcesyjny art. 41 i 43 (różne
  zdarzenia), Kasa Krajowa SKOK art. 55 ust. 1b i 57 (część nadwyżki na fundusz zasobowy, reszta stabilizacyjny),
  zgłoszenia DU/2014/498 (7 i 14 dni, różne czynności), DU/2023/180 art. 34 i 35 (zbieg przepisów karnych),
  zabytki art. 32 i 33 (różne sytuacje), stomatologia szkolna art. 2 ust. 3 i 9 (granice wieku jak w koszyku NFZ),
  administrowanie obrotem art. 34 i 36 (wykorzystanie do 5 % to inny przypadek niż 95 %), CMKP art. 6b ust. 6.
- Czternasta partia (12.12 ok. 3:20), odrzucone: podpis osobisty w dowodzie (DU/2010/1131) art. 12a ust. 3 i 12f
  ust. 2 (certyfikat zamieszczany od 13 lat, ważny od 18, celowo). Słabsze: kompetencje cyfrowe nauczycieli
  (DU/2023/1369) art. 5 ust. 2 i art. 30 ust. 1 (ewidencja laptopów przekazanych rodzicom i przepis o laptopach dla
  uczniów w ustawie o bonie dla nauczycieli; wygląda na pozostałość programu dla uczniów, historii nie ustalaliśmy).
- Piętnasta partia (12.12 ok. 4:00), słabsze: Prawo geologiczne i górnicze art. 175 ust. 2 pkt 1 lit. a (kara za
  niedopełnienie „ciążącego na przedsiębiorcy obowiązku” ewidencji czasu przebywania pod ziemią w kopalniach węgla,
  a art. 117 pkt 3 wymaga tylko ewidencji osób; obowiązek może wynikać z rozporządzenia, nie sprawdzaliśmy),
  bezpieczeństwo morskie art. 36 ust. 2 i 4 (limity 30 % oraz 5/10 % nieprzeprowadzonych inspekcji statków o
  priorytecie I; prawdopodobnie z różnych przepisów dyrektywy 2009/16, nie porównywaliśmy). Odrzucone: zamiana
  nieruchomości z Lasami Państwowymi (DU/2021/1623) art. 2 ust. 1 i 5 ust. 1 pkt 2 (brak dopłat przy zamianie, a
  różnica wartości zapisana w umowie służy roszczeniu po 10 latach), inwestycje naftowe art. 35 ust. 4 i 21 ust. 4
  (lex specialis dla decyzji środowiskowej), dokumenty publiczne art. 17 ust. 1 i 6 (wyraźny wyjątek dla ABW).
- Szesnasta partia (12.12 ok. 4:30), słabsze: doręczenia elektroniczne art. 23 ust. 4 i 24 ust. 1–2 (rezygnacja
  „powoduje wykreślenie” adresu, a podmiot niepubliczny „może zachować” adres, który ust. 2 nazywa już wykreślonym;
  sens: można go odzyskać w ciągu 6 miesięcy), GMO art. 36 ust. 5 („zezwolenie” zamiast „zgoda” we wzorze wniosku),
  postępowanie kompensacyjne stoczni art. 27 ust. 5 („przewodniczący rady wierzycieli” to przewodniczący posiedzenia;
  postępowania zakończone). Odrzucone: zakłady lecznicze dla zwierząt art. 19 (izba działa przez okręgową radę),
  CEIDG art. 5 ust. 4 (zbiorcze określenie „przedstawiciel ustawowy”), nasiennictwo art. 42a i 44 (Główny Inspektor
  dokonuje oceny przez laboratoria).
- Siedemnasta partia (12.12 ok. 5:05), odrzucone: Prawo komunikacji elektronicznej art. 140 ust. 1 pkt 6 i art. 146
  ust. 2 pkt 3 (cofnięcie po 6 miesiącach „od dnia wydania pozwolenia lub dnia rozpoczęcia ich wykorzystywania
  wskazanego w pozwoleniu”, więc termin z pozwolenia jest uwzględniony).
- Osiemnasta partia (12.12 ok. 5:35), słabsze: praca na statkach rybackich art. 2 pkt 5 (zdefiniowane „połowy
  komercyjne” nie występują poza definicją; tekst używa „rybołówstwa komercyjnego”), CPK art. 99 ust. 1 i art. 100
  (wykaz opracowuje nadleśniczy, przekazuje Dyrektor Generalny LP; może być zamierzone). Odrzucone: IPN art. 1 pkt 1
  lit. a i art. 2a (ramy czasowe zbioru dokumentów to nie definicja zbrodni).
- Dziewiętnasta partia (12.12 ok. 6:05), odrzucone: ochrona cudzoziemców art. 89r (Rada 12 osób, ust. 3 reguluje
  tylko 8 z rekomendacji ministrów; pozostałych PRM powołuje wprost na podstawie ust. 1).
- Dwudziesta partia (12.12 ok. 6:35, pojęcia), słabsze: fundusze inwestycyjne art. 276d ust. 10 (to samo prawo do
  wykupu raz „bez opłat manipulacyjnych”, raz „bez opłat inwestycyjnych”; drugie pojęcie nie występuje w
  definicjach), rozwiązanie KDT art. 24 ust. 5–6 (ogłaszana „kwota kosztów osieroconych” nazwana w ust. 6 „kwotą
  zaliczki”). Odrzucone: działalność ubezpieczeniowa art. 115 („towarzystwo inne niż towarzystwo ubezpieczeń
  wzajemnych uznane za małe” to TUW niebędące małym TUW; składnia niezręczna, sens jasny).
- Dwudziesta pierwsza partia (12.12 ok. 7:05), słabsze: przetwarzanie informacji kryminalnych art. 27 ust. 3 pkt 2
  („skład osobowy komisji” usuwającej informację, komisji ustawa nie tworzy). Odrzucone: przepisy przejściowe z
  2001 r. (ostateczność rozrachunku art. 27, „KPWiG” obok „KNF”) i z 2019 r. (dokumenty publiczne art. 76, „Spółka”).
- Dwudziesta druga partia (12.12 ok. 7:35), słabsze: służba zagraniczna art. 88 ust. 4 (przepis przejściowy nadaje
  „stopień dyplomatyczny ambasadora”, a art. 28 ust. 1 zna tylko stopień ambasadora tytularnego), ochrona osób i mienia
  art. 2 pkt 3 (definicja obszaru chronionego wymienia ministrów, kierowników urzędów centralnych i wojewodów, a art. 5
  ust. 3 także Prezesa NBP, KRRiT i KNF). Odrzucone: gry hazardowe art. 71 ust. 1 (podatnikiem jest uczestnik turnieju
  pokera w kasynie, w pozostałych przypadkach podatek płaci urządzający).
- Dwudziesta trzecia partia (12.12 ok. 8:10), odrzucone: Sąd Najwyższy art. 21 § 1 i § 1a (§ 1a to wyraźny
  przepis szczególny o kadencji członków Kolegium z Izby Odpowiedzialności Zawodowej), zdrowie zwierząt art. 56
  ust. 1 pkt 2 i ust. 3 (właściwość dla grup zakładów akwakultury przekraczających województwo rozstrzygnięta w ust. 1).
- Dwudziesta piąta partia (12.12 ok. 9:15), słabsze: żegluga śródlądowa art. 28 ust. 1 i art. 34j ust. 3–4 (dokument
  bezpieczeństwa ma potwierdzać wymagania z art. 27 pkt 1–4, a przegląd techniczny, na którego podstawie się go wydaje,
  obejmuje tylko pkt 1–3; może to być świadomy podział kontroli). Odrzucone: broń i amunicja (DU/2019/1214) art. 115
  (okres przechowywania i okres dostępu to różne rzeczy), podatek akcyzowy art. 12a–12b (karta leżakowania),
  fundusz alimentacyjny (DU/2007/1378) art. 30 (dwa różne tryby umorzenia), komercjalizacja (DU/2005/551) art. 18
  ust. 2 i 6 (wykup przez samą spółkę i przez inne osoby to różne przypadki), odszkodowania funkcjonariuszy art. 37 ust. 1 i 3 (termin na decyzję
  i termin na odwołanie z powodu bezczynności), nazwy miejscowości art. 8 ust. 3–5 (dwa tryby: z inicjatywy
  ministra i na wniosek gminy), koła gospodyń wiejskich art. 12 (wyłączenie w ust. 2 jest szczególne), skarga na
  przewlekłość art. 4 ust. 1b i 2 (ust. 1b to wyraźny przypadek szczególny), spółdzielnie mieszkaniowe art. 4 ust. 7
  i 7[1] (krótszy termin dla kosztów niezależnych to przepis szczególny), lotniska (DU/2009/340) art. 3 i 11 (kara
  dopiero po 95 dniach to łagodniejszy próg sankcji, nie sprzeczność).
- Dwudziesta szósta partia (12.12 ok. 9:50), słabsze: Prawo upadłościowe art. 370a ust. 2 i 3 (minimum 36 miesięcy
  przy umyślnym doprowadzeniu do niewypłacalności i maksimum rok przy spłacie 70 %; ustawa nie mówi, który przepis
  przeważa), rodzicielskie świadczenie uzupełniające (DU/2019/303) art. 8 ust. 3 i 7 (ust. 3 wyłącza odsetki przy pkt 3,
  ust. 7 każe zwracać „z odsetkami” ogólnie; do pogodzenia jako przepis szczególny). Odrzucone: osoby starsze
  (DU/2026/986) art. 2 pkt 7 i art. 24 („senior” zdefiniowany osobno), rybołówstwo art. 24 ust. 1 i 2 (ust. 2 to
  przypadek szczególny), DU/2026/1003 art. 11 ust. 4 pkt 3 i art. 12 ust. 3 (zwrot opłaty obok fikcji wydania opinii
  to nie sprzeczność), DU/2025/146 art. 21 ust. 3 i 4 (zmiana podmiotu obsługującego to przypadek szczególny),
  restytucja dóbr kultury art. 28 (ust. 2–3 to wyjątki), Prokuratoria Generalna art. 66 ust. 5 i 6 (dwa środki
  obok siebie), DU/2023/1722 art. 4 ust. 3 i 4 (różne czynności), TK art. 79 ust. 3 i 4 (ust. 4 dotyczy orzeczenia
  o niekonstytucyjności).
- Dwudziesta siódma partia (12.12 ok. 10:25), słabsze (bez pełnej lektury): morska energetyka wiatrowa (DU/2021/234)
  art. 5 ust. 11–12 (okres między 90 dniami a 24 miesiącami bez skutku dla kaucji), szkolenie specjalizacyjne
  (DU/2017/599) art. 14 ust. 2 i art. 16 ust. 1 pkt 1 (wydłużenie terminu przez ministra a skreślenie po 3 miesiącach
  od daty w EKS), opłata przejściowa art. 11a i 11b (stawki od 2017 r. formalnie nieuchylone obok stawek od 2019 r.),
  FSDN (DU/2025/368) art. 6 ust. 1 pkt 1 i ust. 2 (przewodniczącym może być przedstawiciel ministra, a ust. 2 mówi
  o przewodniczącym, „którym jest minister”). Odrzucone: kierujący pojazdami art. 9 ust. 1 pkt 2 i 4 (niższy wiek dla
  węższego przypadku), Narodowy Plan Rozwoju (DU/2004/1206) art. 14 (dwa etapy), ustrój sądów wojskowych art. 39a
  § 2a (sprawy z art. 30 to wyraźny wyjątek), DU/2018/1716 art. 20 (przepis przejściowy), DU/2015/1994 art. 41
  ust. 5 i 9 (dwa tryby), Prawo budowlane w tekście z nawiasami (artefakt wersji przyszłej), specustawa drogowa
  art. 33c ust. 5 (przepis szczególny dla inwestycji drogowo-obronnych).
- Dwudziesta ósma partia (12.12 ok. 10:55), bez nowych pozycji. Słabsze: fundusze inwestycyjne art. 29 ust. 7a
  (rygor „za składanie fałszywych zeznań” przy klauzuli o „fałszywym oświadczeniu”; to formuła ustawy deregulacyjnej
  DU/2011/622 powtórzona w wielu ustawach, art. 15a ust. 5 tej samej ustawy ma już nowszą), patroni (DU/2022/857)
  art. 5 ust. 4 i 5 (7 dni na przywrócenie nazw bez wskazania, od kiedy, wojewoda działa po 14 dniach od
  doręczenia), świadczenie ratownicze art. 17 ust. 5 i art. 18 ust. 2 (przyznanie od miesiąca wniosku, wypłata od
  miesiąca przyznania; los wyrównania nieopisany), ARiMR/rynek mleka (DU/2004/897) art. 48a ust. 3a, 3b i 3e
  (ust. 3e wymaga spełnienia obu terminów). Odrzucone: zatory płatnicze art. 8 ust. 2, 4 i 4a (ust. 4a to
  przepis szczególny dla podmiotów leczniczych), USP art. 110a i 111, OZE-aukcje (DU/2019/42) art. 18–19, Agencja
  (DU/2014/1533) art. 24 (przepis przejściowy), PESoz art. 37 ust. 5 i art. 40 (ust. 10 to wyraźny wyjątek), Prawo
  celne art. 69 ust. 1 pkt 2 lit. c i pkt 4 (konstrukcja ponownego rozpatrzenia sprawy przez ten sam organ),
  szkolnictwo wyższe art. 279 i 289 (ust. 1a rozciąga art. 289 na 2024 r.), DU/2018/2192 art. 13 (NFZ i jego Prezes).
- Dwudziesta dziewiąta partia (12.12 ok. 11:25), słabsze (bez pełnej lektury): fundusze inwestycyjne art. 13 ust. 1
  i art. 145 ust. 7 (waluta wyceny przy 50 % lokat w walucie a limit 20 % jednej waluty dla funduszu zamkniętego),
  ceny energii (DU/2022/2127) art. 15 i 20 (dwa upusty za 2024 r.). Odrzucone: obrót z zagranicą towarami o znaczeniu
  strategicznym art. 6 ust. 1 i 6 (zezwolenie generalne to przypadek szczególny), linie kolejowe art. 9q ust. 6
  i art. 9y ust. 3e (premia za wcześniejsze wydanie nieruchomości), żegluga śródlądowa art. 37a ust. 3 i 4 (ust. 4 to
  wyjątek), inwestycje obronne (DU/2025/1080) art. 26–27 (rygor natychmiastowej wykonalności), zdrowie zwierząt
  (DU/2025/1795) art. 60 i 65 (grupy przekraczające powiat należą do wojewódzkiego lekarza), PKE art. 444 ust. 1
  pkt 81 i art. 446 ust. 5 (ust. 5 to szczególny wymiar kary), DU/2019/823 art. 8 ust. 2 pkt 3 i 4 (wybór środka),
  akta stanu cywilnego art. 104 ust. 2 i 7 (dostosowanie pisowni na wniosek to wyjątek), cyfryzacja telewizji
  (DU/2011/903) art. 7 ust. 2 (przepis przejściowy wygasły w 2014 r.).
- Trzydziesta partia (12.12 ok. 12:00), słabsze: ratownicy medyczni (DU/2022/2705) art. 183 ust. 4 i art. 187 ust. 2
  (doręczenie orzeczenia „sądu ratowników medycznych”, czyli także Wyższego Sądu Dyscyplinarnego, w 30 dni, a orzeczenia
  WSD w 2 miesiące; do pogodzenia jako przepis szczególny), PAN (DU/2010/619) art. 28 ust. 5 i art. 32 („zastępca
  przewodniczącego” i „wiceprzewodniczący” rady kuratorów). Odrzucone: związek metropolitalny (DU/2026/912) art. 63
  i 87 (przepis przejściowy na lata 2027–2029), OFE (DU/2015/1348) art. 20 i 20a (podstawa opłaty i dane do
  weryfikacji), DU/2021/1641 art. 23 i 59 (dwie kolejności nazwy działów), repatriacja art. 17b ust. 6 i 8a (dopłata
  z ust. 8a ponad limit to świadome podwyższenie), petycje art. 11, opłaty portowe (DU/2011/1368) art. 5 pkt 10a
  i załącznik (taryfa wprost określa swoją długość), Prawo wodne art. 255 pkt 1a i 472aa ust. 4 (podział 10/90 to
  wyjątek w samym art. 472aa), ochrona ludności (DU/2024/1907) art. 95a ust. 3 i 4 (fikcja po dłuższym terminie).
- Trzydziesta pierwsza partia (12.12 ok. 12:30), bez nowych numerów; dopisek do #128 (strzelnice art. 10 ust. 1 i 2).
  Słabsze: broń i amunicja art. 10 ust. 4 pkt 2 lit. c i e i ust. 5 pkt 1 (pozwolenie do ochrony osób i mienia obejmuje
  pistolety maszynowe i „karabinki samoczynne”, a ust. 5 pkt 1 zakazuje pozwolenia na „samoczynną broń palną, zdolną do
  rażenia celów na odległość”, z zastrzeżeniem art. 29 ust. 2, który dotyczy świadectw broni dla podmiotów; oba
  brzmienia z jednej nowelizacji DU/2011/195; wymaga lektury praktyki), wynagrodzenia w spółkach (DU/2016/1202) art. 4
  ust. 2 pkt 3 i 4 (duża spółka spełnia przesłanki obu przedziałów; zamiar oczywisty), ubezpieczenia obowiązkowe
  (DU/2003/1152) art. 2 pkt 12b i 14a (dwa pojęcia z identyczną definicją), medycyna laboratoryjna art. 55 („egzamin
  ustny” raz częścią teoretyczną, raz obok praktycznego), Archidiecezja i Metropolia (DU/2010/43) art. 4. Odrzucone:
  odpady art. 194 ust. 1 pkt 5 i art. 195 (różne obowiązki: art. 50 i art. 233 ust. 2), Prawo budowlane-odbudowa
  (DU/2001/906) art. 7, COVID (DU/2020/374) art. 15zzu1 (wygasły), Prawo bankowe w tekście z nawiasami (artefakt
  wersji przyszłej), SN art. 29 § 3 i 5 (§ 5 to wyraźny wyjątek), bezpieczeństwo morskie art. 20 ust. 1c i 1d.
- Trzydziesta druga partia (12.12 ok. 13:05), słabsze (bez pełnej lektury): Karta Polaka art. 2 ust. 2 i art. 19 pkt 4
  („lub” przy braku zezwolenia na pobyt stały), DU/2026/1287 art. 9 ust. 4 pkt 2 i ust. 6 pkt 2 (odsetki od nadpłaty po
  2 miesiącach od wniosku, zwrot nie wcześniej niż 3 miesiące od zeznania), DU/2001/812 art. 12 ust. 3 (kierunek obrotu
  z Wykazu 3 opisany niejasno), umowa międzynarodowa (DU/2021/230) art. 19 ust. 1 („trzy miesiące” w wersji polskiej,
  „ninety days” w angielskiej). Odrzucone: kredyty preferencyjne (DU/2006/1354) art. 4 ust. 3 („również” wskazuje
  wyjątek), świadczenie wspierające art. 64 i 71 (przepis przejściowy), formuła „fałszywych zeznań” przy klauzuli
  o oświadczeniu w DU/2009/419 art. 8f i DU/2003/1268 art. 10 ust. 7a (formuła z DU/2011/622, jak w 28. partii).
- Trzydziesta trzecia partia (12.12 ok. 13:45), słabsze: poręczenia kredytów mieszkaniowych (DU/2000/1310) art. 5 ust. 3
  (wynagrodzenie „do 3 %” wyegzekwowanej kwoty, ale „nie niższe od rzeczywistych kosztów”; sprzeczne, gdy koszty
  przekraczają 3 %), DU/2003/1611 art. 5 („jednostka koordynująca” to dwaj ministrowie, czynności w liczbie pojedynczej),
  farmaceuci (DU/2021/97) art. 13, 16 i 17 (właściwość NRA różnie opisana), PKE art. 422 ust. 1 pkt 3 i 4 (obok
  rozporządzenia 2019/1782 wymienione uchylone przez nie 278/2009; mogło zostać celowo). Odrzucone: ochrona przyrody/
  zakazy (DU/2021/1718) art. 33 i 34 (kara administracyjna obok karnej to znany wzorzec, nie kolizja tekstu), SN
  art. 75 § 1a i § 6, PKE art. 436 ust. 4 i art. 439 ust. 1 (wyłączenie dotyczy zadań wykonywanych „we własnym
  zakresie”), PKE art. 23 ust. 9 i 10 (ust. 10 „można”), przekształcenie użytkowania wieczystego (DU/2018/1716)
  art. 7 i 11 (art. 11 ust. 1a wprost to rozstrzyga).
- Trzydziesta czwarta partia (12.12 ok. 14:10): #149 i dopisek do #147 (SOP, SKW/SWW). Słabsze: szkolnictwo wyższe
  art. 305 ust. 3 i 4 (wypłaty przez 7 lat, plan na 6 lat), art. 329 ust. 1a (zakres „stypendium doktoranckiego”),
  transport kolejowy art. 25cba ust. 4 i 5 („wyrób” zamiast „podsystem”), gospodarka nieruchomościami art. 4 pkt 6,
  6a i 8 (wycena, określanie wartości, szacowanie), zapasy produktów rolnych (DU/2004/964) art. 2 ust. 2 (nakładające
  się daty w przepisie przejściowym z 2004 r.). Odrzucone: COVID art. 15zk (wygasły), zdrowie zwierząt art. 80–81
  (różne przesyłki), PKE art. 1 ust. 1 (podwójne „1)” to przypis wklejony przez parser), doręczenia elektroniczne
  art. 55 ust. 7 (standardowa formuła: przy winie umyślnej i rażącym niedbalstwie nie działa ograniczenie
  odpowiedzialności).
- Trzydziesta piąta partia (12.12 ok. 14:35), bez nowych numerów; dopisek do #147 (ustawa o CBA art. 99b). Słabsze:
  rynek mocy (DU/2018/9) art. 24 ust. 2 pkt 2 (moc osiągalna utożsamiona z obowiązkiem mocowym), Akademia
  Techniczno-Humanistyczna (DU/2001/1088) art. 1 i 8 (uczelnię tworzy się z dniem 1.10.2001, ustawa weszła w życie
  4.10.2001), inwazyjne gatunki obce (DU/2021/1718) art. 28 ust. 6 (powiadomienie RDOŚ o roślinie „albo materiale
  biologicznym pochodzącym od zwierzęcia”, równolegle z powiatowym lekarzem i WIORiN), SOP art. 21 pkt 4 (kontrola
  w obiektach z art. 3 pkt 1 lit. e i f „w zakresie niezbędnym do realizacji zadań” z lit. a–e; w tekście ogłoszonym
  było analogicznie lit. e i a–d, więc to może być zamierzone). Odrzucone: odpady art. 158 ust. 1 i 2 (R1 to przypadek
  szczególny), świadczenie rekompensacyjne (DU/2019/29) art. 13, ratownicy art. 17 ust. 2 (dotyczy tylko prawa
  wykonywania zawodu na podstawie zgody ministra z art. 7–8), PPSA art. 137 § 2 (sprawozdawca głosuje pierwszy,
  potem kolejność stażu), gospodarka nieruchomościami art. 198i ust. 2 („odpowiednio”), dodatkowe świadczenie
  (DU/2021/432) art. 3 ust. 3 (ta sama formuła co w DU/2020/321; obejmuje ustalenie w obie strony).
- Trzydziesta szósta, ostatnia partia fali 5 (12.12 ok. 14:55): #150–#153. Słabsze (bez pełnej lektury): Agencja Mienia
  Wojskowego art. 127 (fundusz „staje się Funduszem Modernizacji Bezpieczeństwa Publicznego”, a ustawa w 9 miejscach
  używa nazwy z dopiskiem „i Ochrony Ludności”; przepis przejściowy), DU/2017/2371 art. 38d ust. 1 (kwota rezerwy
  10 985 732 tys. zł; sumy składników z innych przepisów nie sprawdzaliśmy), DU/2016/393 art. 5 ust. 1 i art. 7
  (31 sierpnia i 30 września 2016 r.), DU/2022/2463 art. 33 i art. 18 ust. 2 (wyłączenie opinii Rady tylko w art. 13),
  restrukturyzacja górnictwa (DU/2007/1379) art. 4 ust. 2 i art. 4a (spłata do 2015 r. i odroczenie do 2017 r.;
  przepisy wykonane), sądy polubowne (DU/2001/25) art. 37 i 43 (dwie nazwy sądów).

**Fala 5 przeczytana w całości (12.12.2026 ok. 15:00).** 636 wskazań SubQ Savant (1133 ustawy, 101 paczek) przeczytane
ręcznie, od 11.12 wieczorem kolejność wg triage SubQ Snap 1.3. Z fali 5 pochodzą pozycje D6 #35–#153 (119 pozycji, w tym
większość drobnych) oraz kilka dopisków do istniejących pozycji. Najczęstsze typy: odesłanie do przepisu o innej treści,
zdanie przeniesione z innego przepisu bez zmiany zdarzenia lub nazwy (#120, #128, #130, #131), nowelizacja zmieniająca
jeden przepis bez dostosowania drugiego (#140, #142, #146), nakładające się progi (#126, #147, #149), wyliczenia rocznych
limitów krótsze niż wskazany okres (#143, #153).

## Podsumowanie D6 (36 ustaw, 2026-12-11)

Cztery fale, 36 kodeksów i ustaw, 348 wskazań, ok. 2,5 $. Potwierdzone: 34 pozycje D6 (#1–#34) i 14 nowych
odesłań D3 (#38–#51), łącznie 48 pozycji, precyzja ok. 12 %. Szczegóły czwartej fali wyżej; poniżej
podsumowanie pierwszych trzech fal (18 ustaw).

### Fale 1–3 (18 ustaw)

141 wskazań, ok. 1,13 $ łącznie (z biegami nieudanymi i pilotem). Potwierdzone: 11 pozycji D6 (#1–#11, w tym
3 drobne), 5 nowych odesłań D3 (#38–#42, #42 drobne; #38 z pierwszej fali), 2 trafienia znanych D3, 1 błąd
tekstu ujednoliconego. Łącznie 16 nowych pozycji na 141 wskazań, precyzja ok. 11 %. Ustawy podatkowe
dały najmniej (1 z 27): mają dużo przepisów epizodycznych, które model bierze za żywe.

### Pierwsza fala (6 kodeksów)


44 wskazania, koszt ~0,53 $ łącznie z biegami nieudanymi. Potwierdzone: 4 wady merytoryczne D6 (#1–#4),
2 drobne (#5, #6), 1 nowe odesłanie D3 (#38 KP), 2 trafienia znanych D3 (#1, #34), 1 błąd tekstu
ujednoliconego. Precyzja ok. 20–25 %, fałszywe alarmy są przewidywalne (lex specialis, progi) i szybko się
odsiewa. Dwie z czterech wad D6 to koordynacja nowelizacji z brzmieniem przyszłym (KC 2028, KPK 2029), czego
detektory oparte na stanie bieżącym nie widzą.
