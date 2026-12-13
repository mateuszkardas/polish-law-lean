# D2/D3: odesłania do nieistniejących lub uchylonych przepisów

Detektor: `tools/d2_refs.py` (cytaty w tekstach obowiązujących ustaw podstawowych, bez ustaw zmieniających;
teksty: PDF ISAP „tekst ujednolicony”, w razie braku Lexifina). Tu trafiają tylko znaleziska **przeczytane
w źródle**. Pozostałe flagi czekają w `data/flags/d2.jsonl` (gitignored, odtwarzalne).

## Potwierdzone

### 1. Kodeks pracy, art. 304² → „art. 217 § 2”, artykułu bez paragrafów od 2001 r.

- **Przepis:** art. 304² KP (Dz.U. 1974 nr 24 poz. 141, tekst ujednolicony ISAP z 2026-11-18): „Do członków
  rolniczych spółdzielni produkcyjnych […] stosuje się odpowiednio art. 208 § 1, art. 213 § 2, **art. 217 § 2**,
  art. 218, art. 220 § 1 i art. 221 § 1–3.”
- **Stan art. 217:** jeden akapit, bez paragrafów: „Niedopuszczalne jest wyposażanie stanowisk pracy w maszyny
  i inne urządzenia techniczne, które nie spełniają wymagań dotyczących oceny zgodności określonych w odrębnych
  przepisach.”
- **Historia:**
  - Art. 304² dodała nowelizacja Dz.U. 1996 nr 24 poz. 110 (ELI DU/1996/110). Ta sama nowelizacja nadała
    art. 217 dwa paragrafy:
    - § 1: deklaracja zgodności producenta;
    - § 2: „Niedopuszczalne jest wyposażanie stanowisk pracy w maszyny […], które nie uzyskały wymaganego
      certyfikatu […] albo nie posiadają deklaracji zgodności”.
  - Ustawa z 28 kwietnia 2000 r. o systemie oceny zgodności, akredytacji oraz zmianie niektórych ustaw
    (Dz.U. 2000 nr 43 poz. 489, w życiu od 1.01.2001) zmieniła art. 217: „art. 217 otrzymuje brzmienie:
    ‘Art. 217. Niedopuszczalne jest wyposażanie…’”. Paragraf 1 zniknął, a treść dawnego § 2 stała się całym
    artykułem.
  - Art. 304² nie został zaktualizowany.
- **Ocena:** odesłanie wiszące od 26 lat (od 1.01.2001), błąd redakcyjny legislatora. Intencja jest jasna
  (chodzi o całe obecne art. 217), więc skutki praktyczne są niewielkie, ale formalnie przepis odsyła do
  jednostki, która nie istnieje.
- **Lexifina:** nie zgłosiła (brak w `vulnerabilities/data/flags.csv`).

### 2. Prawo o ruchu drogowym, art. 131 ust. 2 pkt 2: upoważnienie oparte na uchylonym art. 130 (od 4.06.2018; poprawione 12.12.2026)

- **Przepis:** art. 131 ust. 2 PoRD (DU/1997/602): „Minister Obrony Narodowej […] określi, w drodze
  rozporządzenia: 1) organizację, warunki i sposób wykonywania czynności, o których mowa w art. 129 ust. 4;
  2) **warunki i tryb współdziałania Żandarmerii Wojskowej z Policją w sprawach, o których mowa w art. 130 ust. 1**.”
- **Stan art. 130:** „(uchylony)”.
- **Historia:**
  - Nowelizacja Dz.U. 2001 nr 125 poz. 1444 (DU/2001/1444, w życiu od 1.01.2002) nadała art. 130 ust. 1
    brzmienie o ewidencji kierowców naruszających przepisy (punkty karne) i w tej samej zmianie dodała w art. 131
    ust. 2 pkt 2.
  - Ustawa z 5 stycznia 2011 r. o kierujących pojazdami (DU/2011/151), art. 125 pkt 13 (część zmieniająca PoRD):
    „uchyla się art. 130”. Ustawa weszła w życie 19.01.2013, ale art. 139 pkt 3 wymienia „art. 125 … pkt 13” wśród
    przepisów, które „wchodzą w życie z dniem 4 czerwca 2018 r.” (termin przesuwany kolejnymi nowelizacjami).
  - Przepis przejściowy art. 136 tej ustawy (w brzmieniu nadanym m.in. ustawą DU/2018/957) każe dla naruszeń
    popełnionych przed dniem z komunikatu ministra (art. 13 ust. 2 ustawy DU/2018/957) stosować stan prawny z dnia
    naruszenia, a kopie wpisów z „ewidencji kierowców naruszających przepisy ruchu drogowego, o której mowa
    w art. 130” przenosi do centralnej ewidencji kierowców. Ewidencja z art. 130 działała więc jeszcze po uchyleniu.
  - Art. 131 ust. 2 pkt 2 został bez zmian.
- **Skutek:** upoważnienie obowiązkowe („określi”) dotyczy spraw z przepisu uchylonego 4.06.2018, którego
  ewidencję po tej dacie utrzymywały tylko przepisy przejściowe.
- **Korekta 12.12.2026:** wcześniej podawaliśmy datę 19.01.2013 („od prawie 14 lat”), wziętą z ogólnej daty wejścia
  w życie ustawy o kierujących pojazdami bez sprawdzenia wyjątków w art. 139. Błąd zgłosił publicznie czytelnik na X
  (@UltherEgo). Ta sama klasa błędu może dotyczyć innych dat: przegląd wszystkich dat „gone” w
  `results/d3_date_audit.md`.
  Jedyne obowiązujące rozporządzenie MON wydane na podstawie art. 131 ust. 2 (Dz.U. 2021 poz. 517) powołuje się
  tylko na **pkt 1**, więc pkt 2 to martwa delegacja.
- **Lexifina:** nie ma PoRD w korpusie, nie mogła tego znaleźć.

### 3. Prawo o ruchu drogowym, art. 100aa ust. 1 pkt 2 → „art. 105 ust. 1 pkt 1” ustawy o kierujących pojazdami, ustępu bez punktów od 4.06.2018 (data poprawiona 12.12.2026)

- **Przepis:** art. 100aa ust. 1 pkt 2 PoRD (centralna ewidencja kierowców gromadzi dane o): „osobach
  nieposiadających uprawnień, które kierując pojazdem popełniły naruszenie określone w przepisach wydanych na
  podstawie **art. 105 ust. 1 pkt 1** ustawy z dnia 5 stycznia 2011 r. o kierujących pojazdami”.
- **Historia:**
  - Pierwotny art. 105 ust. 1 ustawy o kierujących pojazdami (DU/2011/151) miał dwa punkty: „1) sposób
    punktowania i liczbę punktów […]; 2) warunki i tryb przekazywania staroście informacji […]”.
  - Ustawa DU/2015/2281, art. 29 pkt 6 lit. a: „ust. 1 otrzymuje brzmienie: ‘1. Minister […] określi,
    w drodze rozporządzenia, sposób punktowania i liczbę punktów […]’”. Punkt 2 przeniesiono do nowego ust. 2a.
    Ta ustawa weszła w życie 1.01.2016, ale art. 29 pkt 6 był wyjątkiem: według art. 45 pkt 2 miał wejść w życie
    1.01.2017, a art. 7 ustawy DU/2016/2001 przesunął go na 4.06.2018 („2) art. 29 pkt 6, który wchodzi w życie
    z dniem 4 czerwca 2018 r.”).
  - Obecne brzmienie art. 100aa PoRD nadała ustawa DU/2015/1273 (w życiu od 4.06.2018), czyli z tym samym dniem,
    a mimo to z odesłaniem do „pkt 1”.
  - **Korekta 12.12.2026:** wcześniej podawaliśmy datę zmiany 1.01.2016 (główny termin noweli, bez sprawdzenia
    wyjątków). Wychwycił to audyt dat po zgłoszeniu czytelnika (zob. #2); wniosek bez zmian.
- **Ocena:** odesłanie do nieistniejącej jednostki od pierwszego dnia obowiązywania obecnego brzmienia (4.06.2018). Intencja jest
  jasna (chodzi o art. 105 ust. 1). Błąd koordynacji dwóch nowelizacji uchwalonych w tym samym roku.

### 4. „Osoba, o której mowa w art. 1 ust. 1” specustawy ukraińskiej: definicja uchylona 5.03.2026, odesłania zostały

- **Uchylenie:** ustawa z 23.01.2026 o wygaszeniu rozwiązań… (DU/2026/203, w życiu od 5.03.2026), art. 17:
  „W ustawie z dnia 12 marca 2022 r. o pomocy obywatelom Ukrainy […] 1) uchyla się art. 1–4a; 2) uchyla się
  art. 6–12b”. Tekst jednolity DU/2022/583 (stan 2026-10-14): „Art. 1. (uchylony)”.
- **Ta sama ustawa wiedziała o problemie:** w art. 1 nadała art. 52zr ustawy o PIT brzmienie „W przypadku osób
  fizycznych, o których mowa w art. 1 ust. 1 ustawy z dnia 12 marca 2022 r. […], **w brzmieniu obowiązującym
  przed dniem 5 marca 2026 r.**, …”. Takiego zastrzeżenia nie dostały:
  - **art. 52zj ustawy o PIT** (t.j. Dz.U. 2026 poz. 592, stan 2026-09-16): „W przypadku osób fizycznych,
    o których mowa w art. 1 ust. 1 ustawy z dnia 12 marca 2022 r. […], spełnienie warunku określonego w art. 3
    ust. 1a pkt 1 w okresie od dnia 24 lutego 2022 r. do dnia 31 grudnia 2022 r. stwierdza się na podstawie
    pisemnego oświadczenia…”. Bliźniaczy przepis do 52zr, tylko za 2022 r.
  - **art. 23i ust. 1 zd. 3 ustawy o ewidencji ludności** (t.j. Dz.U. 2026 poz. 384, stan 2026-10-08), przepis
    proceduralny stosowany na bieżąco (zastrzeżenie numeru PESEL): „W przypadku osoby, o której mowa w art. 1
    ust. 1 ustawy z dnia 12 marca 2022 r. […], tożsamość wnioskodawcy może być potwierdzona innym dokumentem…”.
  - **art. 8 pkt 24 ustawy o ewidencji ludności**: obecne brzmienie i **przyszłe** brzmienie (nadane ustawą
    DU/2025/1794, wejdzie w życie z dniem z komunikatu z jej art. 17) zawierają „osoby, o której mowa w art. 1
    ust. 1 ustawy z dnia 12 marca 2022 r. […] (Dz. U. z 2025 r. poz. 337, 620, 621, 1301 i 1794 oraz z 2026 r.
    poz. 203)”. Redakcja tekstu jednolitego dopisała do metryki właśnie poz. 203, czyli ustawę, która ten przepis
    uchyliła.
- **Przepisy przejściowe DU/2026/203** (art. 18–54) nie zawierają reguły o odesłaniach do art. 1 ust. 1 (szukane
  „art. 1 ust. 1”, „ustawy zmienianej w art. 17 … w brzmieniu dotychczasowym”). Art. 9 tej ustawy zmienia ustawę
  o ewidencji ludności, ale tylko art. 8 pkt 24a lit. d (status UKR).
- **Ocena:** odesłanie do uchylonej definicji w trzech przepisach dwóch ustaw. Najmocniej dotyczy art. 23i ust. 1
  ustawy o ewidencji ludności, bo tam od 5.03.2026 nie wiadomo, kogo obejmuje ułatwienie, a sam ustawodawca w 52zr
  pokazał, jak to naprawić. W 52zj (okres 2022) da się bronić wykładni historycznej, ale niespójność z 52zr jest
  faktem. Odesłania do art. 13 („świadczenie pieniężne, o którym mowa w art. 13”: CIT art. 38z, Prawo bankowe art. 54a) są zwolnieniami za
  przeszłe okresy, więc ich nie zaliczam.
- **Lexifina:** brak (korpus sprzed 2026 r.).

### 5. „Art. 13 ust. 2 pkt 2 lit. a” ustawy o informatyzacji: uchylona 6.09.2025, cytowana dalej w 7 przepisach

- **Uchylenie:** ustawa z 25.07.2025 o zmianie ustawy o informatyzacji… (DU/2025/1158, ogł. 22.08.2025), art. 1
  pkt 11 lit. b: „w ust. 2 […] w pkt 2: – – wprowadzenie do wyliczenia otrzymuje brzmienie: ‘udostępnia
  w Biuletynie Informacji Publicznej na swojej stronie podmiotowej:’, – – **uchyla się lit. a**”. Art. 17
  (wejście w życie): 14 dni od ogłoszenia, z wyjątkiem m.in. „pkt 11 lit. a i e” (18 miesięcy). Lit. b nie jest
  wyjątkiem, więc lit. a nie obowiązuje od **6.09.2025**. Tekst jednolity (t.j. Dz.U. 2026 poz. 1241):
  „2) udostępnia w Biuletynie Informacji Publicznej na swojej stronie podmiotowej: a) (uchylona) b) testy
  akceptacyjne”. Lit. a mówiła o strukturach dokumentów, formatach danych i protokołach. Ich odpowiednik (nowy
  art. 13 ust. 1 pkt 1 lit. c, „formaty danych oraz protokoły komunikacyjne i szyfrujące”) wchodzi dopiero po
  18 miesiącach.
- **DU/2025/1158 zmienia tylko trzy ustawy** (informatyzacja, kontrola w administracji rządowej, ustawa z 2016 r.
  o informatyzacji działów) i nie ma przepisu przejściowego o tych odesłaniach. Odesłania do lit. a zostały
  w (tekst jednolity, stan):
  - ustawa o systemie ubezpieczeń społecznych art. 47a ust. 1 (2026 poz. 1474, stan 2026-11-24): „oprogramowania,
    którego zgodność z wymaganiami określonymi przez Zakład na podstawie art. 13 ust. 2 pkt 2 lit. a ustawy
    z dnia 17 lutego 2005 r. …”;
  - Prawo farmaceutyczne art. 83 ust. 5 i art. 107 ust. 8 (stan 2026-11-27): „formatów danych oraz protokołów
    komunikacyjnych i szyfrujących, o których mowa w art. 13 ust. 2 pkt 2 lit. a”;
  - ustawa o świadczeniach rodzinnych art. 23 ust. 6 pkt 1 (stan 2026-10-12), o pomocy społecznej art. 23
    ust. 3 pkt 1 (stan 2026-07-29), o pomocy osobom uprawnionym do alimentów art. 15 ust. 10 pkt 1 (stan
    2026-02-03): ta sama formuła;
  - **ta sama ustawa o informatyzacji, art. 21 ust. 1** w obecnym brzmieniu: „badanie poprawności wdrożenia
    rozwiązań, o których mowa w art. 13 ust. 2 pkt 2 lit. a”. Nowe brzmienie art. 21 ust. 1 (badanie wdrożenia
    API) wchodzi w życie dopiero 23.02.2027 (nota ISAP), a lit. a uchylono od razu. Od 6.09.2025 do 22.02.2027 ustawa odsyła
    więc do własnej uchylonej litery.
- **Ocena:** typowy błąd koordynacji. Nowelizacja z różnymi terminami wejścia w życie uchyliła podstawę wcześniej
  niż przepisy, które do niej odsyłają. Dla ZUS (47a) przestaje istnieć podstawa, na której organ
  „określa wymagania”. Pozostałe przepisy opisują „formaty, o których mowa w lit. a”, czyli coś, czego ustawa
  już nie wymaga publikować. Przed publikacją trzeba sprawdzić, czy którąś z tych ustaw nie poprawiono po dacie
  „stan” podanej wyżej.
- **Lexifina:** brak (korpus sprzed 2025 r.).
- **To samo z art. 2 ust. 2 tej ustawy:** DU/2025/1158 art. 1 pkt 3 lit. c „uchyla się ust. 2” (bez odroczenia,
  czyli od 6.09.2025). Treść przeniesiono do nowego ust. 1a. Obecny tekst: „2. (uchylony)”. Nadal „podmioty,
  o których mowa w art. 2 ust. 1 i 2 ustawy z dnia 17 lutego 2005 r.” piszą: Prawo geodezyjne i kartograficzne
  art. 12c ust. 1 pkt 2 oraz ustawa o systemie informacji w ochronie zdrowia art. 8 ust. 1.

### 6. Ustawa o ewidencji ludności, art. 44a ust. 7 pkt 3 lit. b: nowy przepis z 2026 r. odsyła do „art. 5 pkt 14”, uchylonego w 2014 r.

- **Przepis:** „7. Wniosek, o którym mowa w ust. 1, może zawierać: […] 3) zgodę na: […] b) potwierdzenie profilu
  zaufanego, o którym mowa w **art. 5 pkt 14** ustawy z dnia 17 lutego 2005 r. o informatyzacji działalności
  podmiotów realizujących zadania publiczne.”
- **Pochodzenie:** cały rozdział 5a (art. 44a–…) dodała ustawa o wygaszeniu… DU/2026/203, art. 9 (w życiu od
  5.03.2026). Tekst w Dz.U. 2026 poz. 203 brzmi tak samo, więc to nie jest błąd tekstu jednolitego.
- **Stan ustawy o informatyzacji:** art. 5 uchylony ustawą DU/2014/183 („uchyla się art. 5–7, art. 12 i art. 12a”,
  w życiu od 11.05.2014). Tekst jednolity 2026: „Art. 5. (uchylony)”. Profil zaufany jest zdefiniowany
  w **art. 3 pkt 14** („14) profil zaufany – środek identyfikacji elektronicznej […]”).
- **Ocena:** pomyłka numeru artykułu (5 zamiast 3) w przepisie uchwalonym w 2026 r., czyli 12 lat po uchyleniu
  art. 5. Intencja jest oczywista, ale odesłanie formalnie prowadzi do pustego miejsca. To najczystszy przypadek
  z całej listy: nie ma tu kwestii przepisów przejściowych ani dat wejścia w życie.

### 7. (słabszy) Ustawa o ewidencji ludności, art. 23e, 23j, 23k, 23l: „certyfikat, o którym mowa w art. 19e ust. 2a” ustawy o informatyzacji

- **Uchylenie:** ustawa o aplikacji mObywatel (DU/2023/1234, z 26.05.2023), art. 35 pkt 2: „uchyla się art.
  19e–19j” ustawy o informatyzacji. Art. 35 nie jest wśród wyjątków z art. 84, więc uchylenie działa od 14.07.2023.
- **Odesłania dodano później:** ustawa z 7.07.2023 o ograniczaniu skutków kradzieży tożsamości (DU/2023/1394)
  wprowadziła zastrzeganie numeru PESEL z uwierzytelnieniem „przy użyciu certyfikatu, o którym mowa w art. 19e
  ust. 2a ustawy z dnia 17 lutego 2005 r. […] (Dz. U. z 2023 r. poz. 57, 1123 i **1234**)”. Metryka cytuje więc
  ustawę, która art. 19e uchyliła. Cztery takie odesłania nadal są w tekście jednolitym (stan 2026-10-08).
- **Zastrzeżenie:** art. 70 ust. 1 ustawy o mObywatelu: „Certyfikat, o którym mowa w art. 19e ust. 2a ustawy
  zmienianej w art. 35, wydany przed dniem wejścia w życie niniejszej ustawy zachowuje ważność przez okres, na jaki
  został wydany”. Odesłanie ma więc przejściowy desygnat w postaci starych certyfikatów. Nie jest martwe, ale nowa
  ustawa oparła nową procedurę na instrumencie wygaszanym w tym samym czasie. Do raportu tylko z tym zastrzeżeniem.

### 8. Kodeks postępowania cywilnego, art. 913 § 3: komornik poucza o „treści art. 55 pkt 3” ustawy o KRS, uchylonego 1.02.2019

- **Przepis** (t.j. Dz.U. 2026 poz. 468 z późn. zm., stan 2026-12-09): „Równocześnie z pouczeniem wierzyciela
  komornik poucza dłużnika występującego w sprawie bez adwokata […] o skutkach wyjawienia majątku, w szczególności
  o treści **art. 55 pkt 3** ustawy z dnia 20 sierpnia 1997 r. o Krajowym Rejestrze Sądowym”.
- **Co mówił art. 55:** pierwotny tekst ustawy o KRS (Dz.U. 1997 nr 121 poz. 769): „Art. 55. 1. Do rejestru
  dłużników niewypłacalnych wpisuje się z urzędu: […] 3) dłużników, którzy zostali zobowiązani do wyjawienia
  majątku w trybie przepisów Kodeksu postępowania cywilnego…”.
- **Uchylenie:** ustawa z 26.01.2018 o zmianie ustawy o KRS… (DU/2018/398), art. 1 pkt 30: „uchyla się art.
  55–57”. Art. 55 pkt 3 tej ustawy: „art. 1 […] pkt 30 w zakresie uchylenia art. 55 i art. 57 […] wchodzą w życie
  z dniem **1 lutego 2019 r.**”. Tekst jednolity KRS 2026: „Art. 55. (uchylony)”. Ustawa nie ma przepisu
  przejściowego o art. 55 i nie zmienia art. 913 KPC.
- **Ocena:** od prawie 8 lat KPC każe komornikowi pouczać dłużnika o skutku (wpis do rejestru dłużników
  niewypłacalnych), którego podstawa nie istnieje. Pouczenie jest więc wprost wprowadzające w błąd, a nie tylko
  martwe.

### 9. (słabszy) „Umowa o zarządzanie, o której mowa w art. 7 § 1” KSH: art. 7 uchylony 13.10.2022

- **Uchylenie:** ustawa z 9.02.2022 o zmianie KSH… (prawo holdingowe, DU/2022/807), art. 1 pkt 2: „uchyla się
  art. 7”. Art. 37: wejście w życie po 6 miesiącach, czyli 13.10.2022. Ustawa zmienia 18 ustaw, ale nie ustawę
  o nadzorze uzupełniającym nad konglomeratami finansowymi (DU/2005/719) ani ustawę o działalności ubezpieczeniowej
  (DU/2015/1844).
- **Odesłania:** DU/2005/719 art. 3 pkt 7, art. 3 pkt 15 lit. c, art. 4 ust. 1 pkt 1 lit. a, art. 19 pkt 3;
  DU/2015/1844 art. 3 ust. 1 pkt 12 lit. a („grupę podmiotów powiązanych ze sobą umową, o której mowa w art. 7 § 1”).
- **Zastrzeżenie:** art. 21 DU/2022/807: „Do umów, o których mowa w art. 7 ustawy zmienianej w art. 1, zawartych
  przed dniem wejścia w życie niniejszej ustawy stosuje się przepisy dotychczasowe”. Stare umowy więc istnieją
  i odesłanie ma przejściowy desygnat. Definicje grup w prawie finansowym nie objęły jednak nowego mechanizmu
  (grupa spółek, art. 21¹ i nast. KSH). Jako znalezisko słabsze, podobnie jak #7.

### 10. Kodeks wyborczy, art. 42 § 6a pkt 2 i art. 103a § 2b pkt 2: „publiczna aplikacja mobilna, o której mowa w art. 19e ust. 1” ustawy o informatyzacji, uchylonym 14.07.2023

- **Przepisy** (t.j. Dz.U. 2026 poz. 1261, stan 2026-10-08): art. 42 § 6a (mąż zaufania przekazuje nagrania
  czynności komisji) „2) usługi elektronicznej udostępnionej w **publicznej aplikacji mobilnej, o której mowa
  w art. 19e ust. 1** ustawy z dnia 17 lutego 2005 r. […], po uwierzytelnieniu męża zaufania z wykorzystaniem
  certyfikatu, o którym mowa w art. 19e ust. 2a tej ustawy”. Art. 103a § 2b pkt 2 (informacja komitetu
  wyborczego) ma tę samą formułę.
- **Pochodzenie:** ustawa z 26.01.2023 o zmianie ustawy – Kodeks wyborczy (DU/2023/497, w życiu od 31.03.2023).
  Art. 19e wtedy jeszcze obowiązywał.
- **Uchylenie:** ustawa o aplikacji mObywatel (DU/2023/1234), art. 35 pkt 2 „uchyla się art. 19e–19j”, od
  14.07.2023 (zob. #7). Ustawa nie zmienia Kodeksu wyborczego i nie ma ogólnej reguły typu „ilekroć w przepisach
  jest mowa o publicznej aplikacji mobilnej…”. Są tylko art. 70 (stare certyfikaty zachowują ważność) i art. 71
  („Użytkownik publicznej aplikacji mobilnej, o którym mowa w art. 19e […], jest użytkownikiem aplikacji
  mObywatel”). Kolejne nowelizacje Kodeksu (DU/2024/721, 2024/1572, 2024/1907, 2025/1792, 2026/178) tych
  przepisów nie poprawiły.
- **Ocena:** od 14.07.2023, czyli przed wyborami parlamentarnymi 2023, europejskimi 2024 i prezydenckimi 2025,
  Kodeks wyborczy opiera kanał przekazywania nagrań mężów zaufania na definicji z uchylonego przepisu. Art. 71
  daje pomost tylko dla użytkowników, nie dla samej aplikacji ani dla nowych certyfikatów. Mocniejsze niż #7, bo
  przepis odsyła do samej aplikacji, a nie tylko do certyfikatu.

### 11. „Przychód, o którym mowa w art. 10 ust. 5 ustawy o rencie socjalnej”: ust. 5 uchylony 1.01.2022, cytowany w dwóch ustawach

- **Uchylenie:** ustawa z 24.06.2021 o zmianie ustawy o systemie ubezpieczeń społecznych… (DU/2021/1621), art. 6
  pkt 1: „w art. 10: a) ust. 1 otrzymuje brzmienie: ‘1. Prawo do renty socjalnej ulega zawieszeniu lub świadczenie
  to ulega zmniejszeniu w razie osiągania przychodu z tytułu działalności podlegającej obowiązkowi ubezpieczenia
  społecznego, na zasadach określonych w art. 104 ustawy o emeryturach i rentach…’, b) **uchyla się ust. 2–6**”.
  Art. 23 pkt 2: „art. 6 pkt 1 i 2 […] wchodzą w życie z dniem **1 stycznia 2022 r.**”. Ustawa zmienia 10 ustaw,
  ale nie dwie poniższe.
- **Co mówił ust. 5:** pierwotny tekst (Dz.U. 2003 nr 135 poz. 1268): „5. Prawo do renty socjalnej ulega
  zawieszeniu w razie osiągania przychodu innego niż wymieniony w ust. 1–4, zaliczonego do źródeł przychodów
  podlegających opodatkowaniu na zasadach określonych w art. 27 ustawy […] o podatku dochodowym od osób fizycznych
  […], lub osiągania przychodów z tytułu umowy najmu, podnajmu, dzierżawy…”.
- **Odesłania, które zostały:**
  - ustawa o dodatkowym rocznym świadczeniu pieniężnym dla emerytów i rencistów („trzynastka”, DU/2020/321)
    art. 9: „Kwoty dodatkowego rocznego świadczenia pieniężnego nie wlicza się do przychodu, o którym mowa
    w art. 10 ust. 5 ustawy z dnia 27 czerwca 2003 r. o rencie socjalnej.”;
  - ustawa o świadczeniach opieki zdrowotnej (DU/2004/2135) art. 72 ust. 2: „W przypadku zawieszenia prawa do
    renty socjalnej w razie osiągania przychodu z tytułów wymienionych w art. 10 ust. 5 ustawy […] o rencie
    socjalnej (Dz. U. z 2025 r. poz. 420 i 619), […] prawo do świadczeń z ubezpieczenia zdrowotnego wygasa po
    upływie 90 dni…”. Metryka jest aktualna na 2025 r., a odesłanie nie.
- **Ocena:** od 1.01.2022 taki przychód w ogóle nie zawiesza renty socjalnej, więc oba przepisy są puste: jeden
  wyłącza świadczenie z nieistniejącej kategorii, drugi opisuje zawieszenie, które nie może nastąpić. Szkody
  praktycznej raczej nie ma, ale to czysty przypadek nieskoordynowanej nowelizacji (jedna ustawa zmieniła 10
  ustaw i pominęła te dwie).

### 12. (drobne) Ustawa „dekomunizacyjna” art. 3 ust. 4 → art. 102a u.s.g., 90a u.s.p., 88a u.s.w., uchylone 1.06.2017

- **Przepis** (DU/2016/744, brzmienie pierwotne, niezmienione nowelizacją DU/2017/2495): „4. Przepisy art. 98,
  art. 100 i **art. 102a** ustawy […] o samorządzie gminnym […], art. 85, art. 86 i **art. 90a** ustawy […]
  o samorządzie powiatowym […] oraz art. 86, art. 87 i **art. 88a** ustawy […] o samorządzie województwa […]
  stosuje się odpowiednio.”
- **Uchylenie:** nowelizacja KPA z 7.04.2017 (DU/2017/935): „uchyla się art. 102a” (u.s.g.), „uchyla się art.
  90a” (u.s.p.), „uchyla się art. 88a” (u.s.w.). Wejście w życie (art. 18): 1.06.2017. Ustawy dekomunizacyjnej nie
  zmienia.
- **Treść uchylonego art. 102a** (t.j. Dz.U. 2016 poz. 446): „W sprawach, o których mowa w niniejszym rozdziale,
  nie stosuje się przepisów art. 52 § 3 i 4 ustawy […] – Prawo o postępowaniu przed sądami administracyjnymi”.
- **Ocena:** formalnie odesłanie do trzech uchylonych przepisów. Praktycznie bez skutku: reforma z 2017 r.
  zniosła wymóg wezwania do usunięcia naruszenia prawa w ogóle, więc wyłączenie z art. 102a straciło sens. Typowy
  przykład „sierot” po nowelizacji przekrojowej. Do raportu jako ilustracja, nie jako błąd z konsekwencjami.

### 13. Ustawa o zawodzie fizjoterapeuty, art. 54 ust. 13: wynagrodzenie przedstawiciela wojewody na zdalnym PESFZ według uchylonego art. 16 (od 2.09.2022)

- **Przepis** (t.j. aktualny): „13. W trakcie całego czasu trwania zdalnego PESFZ zdający znajduje się pod
  bezpośrednim nadzorem pracownika CEM, przewodniczącego Zespołu Egzaminacyjnego albo przedstawiciela właściwego
  wojewody. **Do przedstawiciela wojewody stosuje się art. 16 ust. 11 pkt 1 i ust. 12.**”
- **Pochodzenie:** ustawa z 14.08.2020 (tzw. covidowa, DU/2020/1493), art. 14 pkt 4: „w art. 54 dodaje się ust.
  9–18”. Odesłanie było wtedy poprawne.
- **Co mówił art. 16** (t.j. Dz.U. 2019 poz. 952): „11. Członkom Zespołów Egzaminacyjnych, o których mowa w ust. 2
  [PEF], przysługuje: 1) wynagrodzenie za udział w pracach tego Zespołu, w wysokości nie wyższej niż 500 zł dla
  Przewodniczącego oraz nie wyższej niż 300 zł dla członka; […] 12. Szczegółowe warunki wypłaty wynagrodzenia,
  o którym mowa w ust. 11 pkt 1, […] określa, w drodze zarządzenia, dyrektor CEM.”
- **Uchylenie:** ustawa z 5.08.2022 o zmianie ustawy o zawodach pielęgniarki i położnej… (DU/2022/1733, ogł.
  18.08.2022), w części zmieniającej ustawę o zawodzie fizjoterapeuty: „3) uchyla się art. 15–20” (likwidacja
  PEF). Wejście w życie (art. 11): 14 dni od ogłoszenia, czyli 2.09.2022. Art. 54 nie został zmieniony. Tekst
  jednolity: „Art. 16. (uchylony)”.
- **Ocena:** art. 54 ust. 10–18 to stałe przepisy (zdalny PESFZ „w uzasadnionych przypadkach […] zagrożenia
  epidemicznego lub innych okoliczności”). Od 2.09.2022 podstawa i limit wynagrodzenia przedstawiciela wojewody
  odsyłają do nieistniejącego przepisu. Skutek jest konkretny: brak ustawowej stawki i upoważnienia dla dyrektora
  CEM.

### 14. Ustawa o Krajowym Centrum Przetwarzania Danych, art. 34 ust. 8: wyłącza „art. 281 ust. 1” Prawa wodnego zamiast art. 261 ust. 1 (od uchwalenia)

- **Przepis** (Dz.U. 2023 poz. 1501, tekst ogłoszony, w życiu od 17.08.2023): „8. W przypadku zawarcia
  porozumienia, o którym mowa w ust. 1, albo uzyskania decyzji, o której mowa w ust. 3, w stosunku do gruntów
  stanowiących własność Skarbu Państwa pokrytych wodami przepisu **art. 281 ust. 1** ustawy z dnia 20 lipca 2017 r.
  – Prawo wodne nie stosuje się.” Sens: inwestor płaci opłaty z porozumienia lub decyzji (ust. 2 i 4) i nie płaci
  drugiej opłaty z Prawa wodnego.
- **Ten sam przepis w innych specustawach inwestycyjnych** (identyczny szablon „ust. 8”) zawsze wyłącza **art. 261
  ust. 1**: DU/2009/700 art. 25a ust. 8 (dodany ustawą DU/2018/1590), DU/2015/1265 art. 22a ust. 8, DU/2019/630 art. 31 ust. 8,
  DU/2019/1924 art. 29 ust. 8, DU/2025/1080 art. 30 ust. 8.
- **Co mówiły te przepisy w 2023 r.** (t.j. Prawa wodnego Dz.U. 2023 poz. 1478):
  - art. 261 ust. 1: „Grunty pokryte wodami stanowiące własność Skarbu Państwa, niezbędne do prowadzenia
    przedsięwzięć związanych z: […] 4) infrastrukturą transportową lub przesyłową, […] 8) infrastrukturą
    telekomunikacyjną […] – oddaje się w użytkowanie za opłatą roczną.” To jest przepis, który miał być wyłączony;
  - art. 281 ust. 1: „Wysokość opłaty podwyższonej, o której mowa w art. 280 pkt 1, w przypadku: 1) dokonywania
    poboru wód […] bez wymaganego pozwolenia wodnoprawnego […] ustala się w wysokości 500% opłaty zmiennej…”. Ten
    przepis nie ma nic wspólnego z gruntami pokrytymi wodami.
- **Potem:** art. 281 uchyliła ustawa o rewitalizacji rzeki Odry (DU/2023/1963, art. 13 pkt 22, od 1.01.2024),
  więc dziś odesłanie prowadzi do przepisu uchylonego. Wcześniej prowadziło do niewłaściwego.
- **Ocena:** literówka 261 → 281 w szablonowym przepisie. Skutek: wyłączenie obowiązku użytkowania za opłatą roczną
  formalnie nie działa w przypadku KCPD, czyli inwestor może być obciążony podwójnie (opłata z porozumienia albo
  decyzji i opłata roczna z Prawa wodnego). Wykładnia celowościowa pewnie to naprawi, ale tekst jest błędny od
  dnia ogłoszenia. Do raportu jako przykład wady wykrywalnej przez porównanie z bliźniaczymi ustawami.

### 15. Ustawa o KCPD, art. 18 ust. 2 pkt 1 lit. e: nowelizacja z 2026 r. poprawiła bliźniaczy art. 19, a ten pominęła

- **Uchylenie:** ustawa z 29.05.2026 o zmianie ustawy o zarządzaniu kryzysowym… (wdrożenie dyrektywy CER,
  DU/2026/815, w życiu od 4.07.2026): „uchyla się art. 5–6d” ustawy o zarządzaniu kryzysowym, w tym art. 5b
  (jednolity wykaz infrastruktury krytycznej). Nowy wykaz jest w art. 6r ust. 1.
- **Ta sama ustawa naprawiła jedno odesłanie w ustawie o KCPD**, art. 25: „w art. 19 w ust. 2 w pkt 5 wyrazy ‘w
  jednolitym wykazie obiektów, instalacji, urządzeń i usług wchodzących w skład infrastruktury krytycznej, o którym
  mowa w art. 5b ust. 7 pkt 1’ zastępuje się wyrazami ‘w wykazie, o którym mowa w art. 6r ust. 1’”.
- **Pominęła identyczną frazę w art. 18 ust. 2 pkt 1 lit. e** (tekst ujednolicony „Dz. U. z 2023 r. poz. 1501,
  z 2026 r. poz. 815”, stan 2026-07-07): „…których mienie zostało ujawnione w jednolitym wykazie obiektów,
  instalacji, urządzeń i usług wchodzących w skład infrastruktury krytycznej, o którym mowa w art. 5b ust. 7 pkt 1
  ustawy z dnia 26 kwietnia 2007 r. o zarządzaniu kryzysowym…”.
- **Ocena:** ten sam wzorzec co w #4: nowelizator poprawił jedno wystąpienie frazy, a drugie, kilka artykułów
  wcześniej, zostało. Od 4.07.2026 art. 18 opisuje spółki przez wpis do nieistniejącego wykazu. W innych
  obowiązujących ustawach odesłania do art. 5b ust. 7 nie znalazłem (zostało tylko w uchylonej ustawie Prawo
  zamówień publicznych z 2004 r. i w ustawie zmieniającej z 2019 r.).

### 16. (drobne) Ustawa o izbach aptekarskich, art. 8 ust. 4c pkt 4 → „akredytacja określona w art. 107a ust. 1” Prawa farmaceutycznego, uchylonego 16.04.2021

- **Przepis** (brzmienie nadane ustawą DU/2018/1669, w życiu od 1.10.2018): dane z rejestru farmaceutów mogą być
  udostępnione „4) szkołom wyższym prowadzącym studia na kierunku farmacja, które uzyskały akredytację określoną
  w **art. 107a ust. 1** ustawy z dnia 6 września 2001 r. – Prawo farmaceutyczne”. Ust. 4c dodała ustawa
  DU/2015/1991, ta sama, która wprowadziła art. 107a (akredytacja jednostek szkolenia specjalizacyjnego).
- **Uchylenie:** ustawa z 10.12.2020 o zawodzie farmaceuty (DU/2021/97, ogł. 15.01.2021, art. 96: 3 miesiące od
  ogłoszenia, według ELI od 16.04.2021): w Prawie farmaceutycznym „14) uchyla się rozdział 7a”. Tekst jednolity:
  „Rozdział 7a (uchylony)”. Akredytację udziela teraz dyrektor CMKP na podstawie art. 45 ustawy o zawodzie farmaceuty.
- **Ta sama ustawa zmieniła art. 8 ustawy o izbach aptekarskich** („w art. 8 ust. 1 otrzymuje brzmienie: ‘1. Rejestr
  farmaceutów prowadzi okręgowa rada aptekarska.’”), ale ust. 4c pkt 4 zostawiła. Późniejsze nowelizacje art. 8
  nie zmieniały.
- **Zastrzeżenie:** art. 87 ust. 1 DU/2021/97: jednostki z dotychczasowymi uprawnieniami stają się jednostkami
  szkolącymi „na okres akredytacji udzielonej im na podstawie dotychczasowych przepisów”, więc odesłanie ma
  przejściowy desygnat. Poza tym pkt 1 tego samego wyliczenia („uczelniom wyższym”) i tak obejmuje te szkoły.
- **Ocena:** skutek praktyczny żaden, ale to ten sam wzorzec co #4 i #15: nowelizator zmienił ust. 1 tego samego
  artykułu i nie zauważył odesłania w ust. 4c.

### 17. Ustawa o transporcie drogowym, art. 18 ust. 1 pkt 1 lit. c i d: właściwość burmistrza do zezwoleń w komunikacji miejskiej opisana przez art. 4 pkt 7a, uchylony 1.03.2011

- **Przepis** (t.j., stan 2026-08-19): zezwolenie na przewozy regularne w krajowym transporcie drogowym wydaje
  „c) burmistrza albo prezydenta miasta, któremu powierzono to zadanie na mocy porozumienia, **o którym mowa w art. 4
  pkt 7a** – na wykonywanie przewozów na liniach komunikacyjnych w komunikacji miejskiej w granicach określonych
  **w art. 4 pkt 7a lit. a albo lit. b**, d) burmistrza albo prezydenta miasta, będącego siedzibą związku międzygminnego,
  **o którym mowa w art. 4 pkt 7a** – […] na obszarze gmin, które utworzyły związek międzygminny”.
- **Co mówił art. 4 pkt 7a** (dodany ustawą DU/2003/1452, od 28.09.2003): „7a) komunikacja miejska — przewóz
  regularny wykonywany w ramach lokalnego transportu zbiorowego w granicach administracyjnych miasta albo: a) miasta
  i gminy, b) miast albo miast i gmin sąsiadujących — jeżeli zawarły porozumienie lub utworzyły związek
  międzygminny w sprawie wspólnej realizacji komunikacji na swoim obszarze”. Tekst jednolity: „7a) (uchylony)”.
- **Uchylenie:** ustawa o publicznym transporcie zbiorowym (DU/2011/13), art. 73 pkt 1 lit. b „uchyla się pkt 7a”.
  Art. 90: ustawa wchodzi w życie 1.03.2011, z wyjątkiem m.in. art. 73 pkt 1 lit. a i pkt 2–8 (wtedy: od 1.01.2017).
  Lit. b nie jest wyjątkiem, więc pkt 7a nie obowiązuje od **1.03.2011**.
- **Nowe brzmienie art. 18 nigdy nie weszło w życie:** art. 73 pkt 2 tej ustawy dawał art. 18 ust. 1 nowe
  brzmienie (bez odesłań do pkt 7a), ale jego wejście w życie przesuwano co roku (DU/2016/1342, DU/2017/2371,
  DU/2018/2435, DU/2019/2493, DU/2020/2400, DU/2021/2445, DU/2022/2666), aż ustawa DU/2023/1720 (art. 1 pkt 29,
  od 28.09.2023) uchyliła art. 73 pkt 2–8 w ogóle. Stary art. 18 został więc na stałe, a ustawodawca w 2023 r. go
  nie poprawił (ta sama ustawa odsyła do zezwoleń z „art. 18 ust. 1 pkt 1 ustawy o transporcie drogowym”).
- **Pomost przejściowy się skończył:** do 2025 r. art. 79 ust. 1–2 ustawy o publicznym transporcie zbiorowym
  pozwalał prowadzić przewozy regularne „na podstawie przepisów dotychczasowych”, co dawało argument za stosowaniem
  starej definicji. Ust. 1 i 2 uchyliła ustawa DU/2025/1843 (art. 4 pkt 2 lit. a, z mocą od 1.01.2026, art. 8 pkt 2).
- **Ocena:** od 15 lat przepis o **właściwości organu** odsyła do uchylonej definicji. Granice, w których burmistrz
  z porozumienia (lit. c) wydaje zezwolenie, są określone wyłącznie przez „art. 4 pkt 7a lit. a albo lit. b”, czyli
  przez tekst, którego nie ma. Pojęcie komunikacji miejskiej definiuje dziś art. 4 ust. 1 pkt 4 ustawy o publicznym
  transporcie zbiorowym, ale ma trzy litery zamiast dwóch („a) miasta i gminy, b) miast, albo c) miast i gmin
  sąsiadujących”), więc „lit. a albo lit. b” nie da się na nią przenieść wprost. Ustawa o transporcie drogowym do
  niej nie odsyła. Wydawanie tych zezwoleń to bieżąca praktyka gmin, więc skutek jest realny.

### 18. (drobne) Ustawa o żegludze śródlądowej, art. 70 ust. 2: wyjątek dla ust. 3, którego uchylenie było już uchwalone

- **Przepis:** „2. Opłaty, z wyjątkiem **ust. 3**, 3a, art. 26a ust. 1, art. 34d ust. 1 oraz art. 37a ust. 9 i 10,
  pobierają organy administracji żeglugi śródlądowej.” Brzmienie nadane ustawą z 15.03.2019 (DU/2019/642, art. 1
  pkt 31 lit. b, w życiu 14 dni po ogłoszeniu 5.04.2019).
- **Ust. 3** (t.j. Dz.U. 2019 poz. 1568): „Opłaty za rejestrację statków używanych wyłącznie do celów sportowych lub
  rekreacyjnych pobiera właściwy polski związek sportowy.” Przypis 120 tego tekstu jednolitego: „W tym brzmieniu
  obowiązuje do wejścia w życie zmiany […]”.
- **Uchylenie było już ogłoszone:** ustawa z 12.04.2018 o rejestracji jachtów… (DU/2018/1137, ogł. 13.06.2018),
  art. 21 pkt 17: „w art. 70 uchyla się ust. 3 i 5”. Wejście w życie: art. 32, pierwotnie 1.01.2020, po zmianie
  przez DU/2019/1716 (art. 9) **1.08.2020**.
- **Ocena:** nowelizator z 2019 r. wpisał do wyjątków przepis, którego uchylenie od roku wisiało w Dzienniku Ustaw.
  Od 1.08.2020 ust. 2 wylicza wyjątek z nieistniejącego ustępu. Skutku praktycznego nie ma (rejestrację jachtów
  przejęli starostowie), ale to wzorcowy błąd koordynacji dwóch równoległych nowelizacji.

### 19. Ustawa o planowaniu rodziny, art. 4a: przepisy towarzyszące przesłankom, które utraciły moc (1997 i 2021), nigdy nie zostały uprzątnięte

Ujęcie czysto legislacyjne: nie oceniamy treści przesłanek ani wyroków. Chodzi o to, że po utracie mocy przepisu
ustawodawca nie usunął ani nie dostosował przepisów, które do niego odsyłają.

- **Pkt 4** (przesłanka dodana nowelizacją DU/1996/646) utracił moc z dniem ogłoszenia obwieszczenia Prezesa TK
  z 18.12.1997 (DU/1997/1040, według ELI w życiu od 23.12.1997) w związku z wyrokiem K 26/96: „art. 1 pkt 5 –
  w zakresie dotyczącym art. 4a ust. 1 pkt 4”. Tekst jednolity: „4) (utracił moc)”.
- **Pkt 2** utracił moc z dniem ogłoszenia wyroku K 1/20 (DU/2021/175, 27.01.2021): „Art. 4a ust. 1 pkt 2 […] jest
  niezgodny z art. 38 […]”; w pozostałym zakresie (m.in. ust. 2 zd. 1) TK umorzył postępowanie. Status tego wyroku
  jest w Polsce sporny (skład TK); Dz.U. i ISAP traktują pkt 2 jako „utracił moc”. Część o pkt 4 tego sporu nie
  dotyczy.
- **Odesłania, które zostały** (t.j., stan ISAP):
  - ust. 2: „W przypadkach określonych w ust. 1 pkt 2 przerwanie ciąży jest dopuszczalne do chwili osiągnięcia przez
    płód zdolności do samodzielnego życia […]; w przypadku określonym w ust. 1 pkt 3 lub 4, jeżeli […] nie upłynęło
    więcej niż 12 tygodni” (zd. 1 w całości o pkt 2, zd. 2 częściowo o pkt 4);
  - ust. 3 i ust. 5: „ust. 1 pkt 1 i 2”;
  - **ust. 6** (oświadczenie i konsultacja „w przypadku, o którym mowa w ust. 1 pkt 4”), **ust. 7** (cel konsultacji
    z ust. 6) i **ust. 10** (upoważnienie do rozporządzenia o konsultacjach z ust. 6) dotyczą wyłącznie pkt 4, więc
    od 23.12.1997 (prawie 29 lat) nie mają żadnego zastosowania.
- **Rozporządzenie nadal „obowiązujące”:** rozporządzenie MZiOS z 13.02.1997 w sprawie kwalifikacji osób innych niż
  lekarz, uprawnionych do przeprowadzania konsultacji (DU/1997/104, „Na podstawie art. 4a ust. 10”, w życiu od
  8.03.1997) ma w ELI status „obowiązujący”. Formalnie jego podstawa (ust. 10) nie jest uchylona, więc nasz D1 go nie
  wychwycił, ale reguluje procedurę dla przesłanki, której nie ma od 1997 r.
- **Ustawodawca zmieniał ustawę później i tego nie poprawił:** DU/1999/32 (od 1.06.1999) zmieniła art. 4, a ustawa
  o działach administracji (DU/1997/943, od 1.04.1999) zmieniła nawet sam art. 4a ust. 10 (nazwa ministra), choć
  uchwalono ją przed utratą mocy pkt 4.
- **Ocena:** typowy przypadek niedokończonej „sanacji” po wyroku TK. Tekst ustawy zawiera procedury i upoważnienie,
  które od dziesięcioleci nie mogą być zastosowane. To osobna klasa wad, które warto liczyć: martwe delegacje
  i martwe rozporządzenia wynikające z utraty mocy przepisu merytorycznego, a nie z uchylenia samej podstawy.

### 20. (drobne) Prawo upadłościowe, art. 264 ust. 1: „Z zastrzeżeniem art. 296”, uchylonego z całym tytułem VI 1.01.2016

- **Przepis:** „1. Z zastrzeżeniem art. 296, po zakończeniu lub umorzeniu postępowania upadłościowego wyciąg
  z zatwierdzonej przez sędziego-komisarza listy wierzytelności (…) jest tytułem egzekucyjnym przeciwko upadłemu.”
  Brzmienie nadane ustawą z 6.03.2009 (DU/2009/434, art. 1 pkt 80), w życiu 30 dni po ogłoszeniu, czyli 2.05.2009
  według ELI. Tekst jednolity ISAP (stan z 2026 r.) ma to brzmienie.
- **Art. 296** (tytuł VI, upadłość z możliwością zawarcia układu): wyciąg z listy wierzytelności z wypisem
  postanowienia zatwierdzającego układ był tytułem egzekucyjnym także przeciwko poręczycielowi układu.
- **Uchylenie:** Prawo restrukturyzacyjne (DU/2015/978), art. 428 pkt 163: „uchyla się tytuł VI”. Wejście w życie
  1.01.2016 (art. 456). Ta sama ustawa przepisała art. 306, ale art. 264 zostawiła bez zmian. Układ w upadłości
  reguluje teraz tytuł V (art. 266a–266f), który w art. 266f odsyła do Prawa restrukturyzacyjnego. Żadna z 89
  nowelizacji Prawa upadłościowego nie zmieniła odesłania w art. 264.
- **Ocena:** od 1.01.2016 zastrzeżenie odsyła do nieistniejącego przepisu. Skutek jest niewielki, bo materia przeszła
  do art. 266a–266f i Prawa restrukturyzacyjnego, ale to typowy nieuprzątnięty ślad po uchyleniu całego tytułu.
  Wykryte po poprawce: „Tytuł VI (uchylony)” bez numerów artykułów, więc parser widział tu „brak celu”, a nie
  „cel uchylony” (`tools/d3_missing_check.py`).

### 21. (drobne) Ustawa o zawodach lekarza, art. 16i ust. 5 pkt 2 i art. 16oa ust. 2 pkt 2: odesłania do PEM, który nigdy nie wszedł w życie

- **Przepisy:** art. 16i ust. 5 pkt 2: „samodzielne dyżury medyczne – po uzyskaniu zgody kierownika specjalizacji
  albo zgodnie z art. 16ph ust. 7”; art. 16oa ust. 2 pkt 2: prawo do „płatnego urlopu szkoleniowego, o którym mowa
  w art. 16h ust. 2 pkt 2, 3 i 5, art. 16pc i art. 16s ust. 2”. Oba dodała ustawa z 16.07.2020 (DU/2020/1291,
  art. 1 pkt 28 lit. f i pkt 35). Weszły w życie z terminem ogólnym, 14 dni po ogłoszeniu, czyli 8.08.2020.
  Obowiązują w tekście jednolitym z 2023 r. (DU/2023/1516) i w obecnym tekście ISAP.
- **Cel:** ta sama ustawa w art. 1 pkt 37 dodawała art. 16pa–16pi o Państwowym Egzaminie Modułowym (PEM).
  Art. 16pc to 2 dni urlopu szkoleniowego na PEM, a art. 16ph to świadectwo PEM. Termin: 1.01.2022, potem
  1.01.2023 (tekst jednolity DU/2022/1731, odnośnik 27: „Wejdzie w życie z dniem 1 stycznia 2023 r., na
  podstawie art. 28 pkt 1 lit. f”).
- **Uchylenie przed wejściem w życie:** ustawa z 16.11.2022 (DU/2022/2770), art. 13 pkt 1 lit. a: „w art. 1:
  uchyla się pkt 37” ustawy z 2020 r. Art. 13 wszedł w życie z dniem ogłoszenia, 27.12.2022 (art. 29). Ustawa
  DU/2022/2770 nie zmieniła ani art. 16i, ani art. 16oa, a słowo „PEM” w ogóle w niej nie pada. Tekst jednolity
  z 2023 r. nie ma już art. 16pa–16pi, nawet z adnotacją „uchylony”.
- **Ocena:** od 8.08.2020 do 27.12.2022 odesłania wskazywały przepisy jeszcze nieobowiązujące. Od 27.12.2022
  wskazują przepisy, które nigdy nie zaczną obowiązywać. Alternatywa „zgodnie z art. 16ph ust. 7” i urlop
  „o którym mowa w art. 16pc” są puste. Skutek praktyczny jest niewielki, bo PEM zniesiono, ale to nieuprzątnięty
  ślad po rezygnacji z egzaminu.

### 22. (drobne) Ustawa o źródłach ciepła (DU/2022/1967), art. 30 ust. 4c: „korektę wniosku, o którym mowa w art. 4a” zamiast „w ust. 4a”

- **Przepis:** „4c. Wojewoda może nie częściej niż raz w miesiącu złożyć korektę wniosku, o którym mowa w art. 4a.
  Minister właściwy do spraw energii przekazuje środki wojewodzie w terminie do 30 dni od dnia otrzymania korekty
  wniosku.” Dodany ustawą z 8.02.2023 (DU/2023/295, art. 1 pkt 18 lit. d), w życiu od 15.02.2023 (art. 21: dzień
  po ogłoszeniu 14.02.2023). Tak brzmi już oryginał w Dzienniku Ustaw, a nie tylko tekst ISAP.
- **Cel:** ustawa nie ma i nigdy nie miała art. 4a (po art. 4 jest art. 5). Wniosek wojewody, do którego pasuje
  „korekta”, opisuje art. 30 ust. 4a, dodany tą samą nowelizacją: wojewoda „składa co kwartał” wniosek o środki
  na wyrównania. Analogiczna korekta w ust. 4f–4g z 2024 r. nie ma już odesłania.
- **Ocena:** błąd jednostki redakcyjnej („art.” zamiast „ust.”) od pierwszego dnia obowiązywania. Intencja jest
  oczywista, więc skutek jest znikomy. Przy okazji: art. 30 ust. 5 pkt 3 z tej samej nowelizacji ma „o których
  mowa w 12c ust. 10 pkt 2” bez „art.” (oryginał DU/2023/295), a tekst ISAP ma „nieczęściej” zamiast „nie częściej”
  z oryginału.

### 23. (historyczne, 2009–2010) Ustawa o poręczeniach i gwarancjach, art. 42c ust. 5 → art. 38 ust. 3 i art. 39, uchylone z rozdziałem 9

- **Przepis:** „5. Do poręczenia, o którym mowa w ust. 1, stosuje się odpowiednio art. 2b ust. 1, art. 34, 38 ust. 3
  oraz art. 39.” Dodany ustawą o pomocy publicznej i restrukturyzacji publicznych ZOZ (DU/2005/684, art. 43),
  w życiu od 21.05.2005. Dotyczy poręczeń BGK dla ZOZ w restrukturyzacji. Według ust. 6 można ich było udzielać
  najdłużej do 31.12.2010.
- **Cel:** rozdział 9 („Poręczenia i gwarancje udzielane przez Bank Gospodarstwa Krajowego ze środków Krajowego
  Funduszu Poręczeń Kredytowych”, art. 35–39; tekst jednolity DU/2003/1689). Art. 38 ust. 3 odsyłał szczegółowe
  warunki i opłaty do umowy ministra finansów z BGK, a art. 39 dotyczył planu finansowego KFPK.
- **Uchylenie:** DU/2009/545, art. 1 pkt 10 („uchyla się rozdział 9”), w życiu z ostatnim dniem miesiąca, w którym
  ustawa weszła w życie (art. 25), czyli 31.05.2009. Ta sama ustawa w pkt 11 zmieniła art. 42c ust. 1 i ust. 2
  pkt 1, ale ust. 5 zostawiła bez zmian.
- **Ocena:** od 31.05.2009 do końca okresu udzielania poręczeń (31.12.2010) odesłanie wskazywało nieistniejące
  przepisy. Później przepis jest martwy, ale nadal widnieje w tekście jednolitym. To wada historyczna, w Lean
  zapisana z `citing_until`, więc nie liczy się do „wiszących dziś”.

### 24. Ustawa o izbach aptekarskich, art. 8: odesłania do uchylonego rozdziału 7a Prawa farmaceutycznego

- **Przepisy:** art. 8 ust. 2 pkt 2 lit. g (rejestr farmaceutów zawiera „informacje dotyczące dopełnienia obowiązku
  podnoszenia kwalifikacji zawodowych wynikającego z art. 107zf ust. 1 ustawy (…) – Prawo farmaceutyczne”) oraz
  ust. 4c pkt 4 (dane z rejestru udostępnia się „szkołom wyższym (…), które uzyskały akredytację określoną
  w art. 107a ust. 1 ustawy (…) – Prawo farmaceutyczne”). Oba dodała ustawa DU/2015/1991 (art. 3 pkt 2), w życiu
  od 1.05.2016. Ust. 4c pkt 4 przeredagowano ustawą DU/2018/1669 (art. 17) z tym samym odesłaniem. Oba brzmienia
  są w obwieszczeniu z 7.11.2025 (DU/2025/1693).
- **Cel:** rozdział 7a Prawa farmaceutycznego (art. 107a–107zf, kształcenie podyplomowe farmaceutów). Uchyliła go
  ustawa o zawodzie farmaceuty (DU/2021/97, art. 83 pkt 14), w życiu od 16.04.2021. Materię przejęła ta ustawa
  (ustawiczny rozwój zawodowy; akredytacja jednostek szkolących w art. 45).
- **Ta sama ustawa** w art. 82 zmieniła ustawę o izbach aptekarskich, w tym art. 8 ust. 1, ale ust. 2 pkt 2 lit. g
  i ust. 4c pkt 4 zostawiła. Późniejsze nowelizacje (DU/2023/1972, DU/2025/619) też ich nie poprawiły.
- **Ocena:** od 16.04.2021 dwie pozycje rejestru farmaceutów odsyłają do nieistniejących przepisów. Obowiązek
  i akredytacja nadal istnieją, ale w innej ustawie, więc wykładnia ratuje sens. Tekst jest jednak błędny od ponad
  pięciu lat.

### 25. Ustawa o bezpieczeństwie osób przebywających na obszarach wodnych, art. 33 ust. 9 → PoRD art. 127 (od 2013 r. art. 129j)

- **Przepis:** „9. Do badania w celu ustalenia w organizmie obecności środka działającego podobnie do alkoholu
  stosuje się odpowiednio art. 127 ustawy z dnia 20 czerwca 1997 r. – Prawo o ruchu drogowym”. W oryginale
  (DU/2011/1240) od 1.01.2012. W tekście ISAP z 2026 r. adres publikacyjny PoRD uaktualniono do „Dz. U. z 2022 r.
  poz. 988”, ale numer artykułu został ten sam.
- **Cel:** PoRD art. 127 (tekst jednolity DU/2012/1137): „Badanie w celu ustalenia w organizmie obecności środka
  działającego podobnie do alkoholu przeprowadza się przy użyciu metod niewymagających badania laboratoryjnego (…)”.
  Ustawa o kierujących pojazdami (DU/2011/151, art. 125 pkt 10 lit. j) uchyliła cały rozdział 4 działu IV PoRD
  (art. 122–128), w życiu od 19.01.2013. Treść przeniesiono do działu V. Dziś to art. 129j PoRD, prawie słowo
  w słowo. W tekstach jednolitych PoRD z 2017, 2018 i 2022 r. nie ma już art. 127.
- **Ocena:** od 19.01.2013, czyli od niemal 14 lat, odesłanie wskazuje uchylony przepis. Adres publikacyjny
  uaktualnia obwieszczenie Marszałka, które numeru zmienić nie może. Ustawodawca, mimo 9 nowelizacji tej ustawy, tego
  nie poprawił. Właściwy cel jest oczywisty (art. 129j), więc skutek jest interpretacyjny,
  a nie merytoryczny.

### 26. Inspekcja Handlowa art. 3 ust. 1 pkt 1e i recykling pojazdów art. 28 ust. 2a → homologacja w PoRD (art. 70c, 70zm), przeniesiona w 2023 r.

- **Przepisy:** ustawa o Inspekcji Handlowej, art. 3 ust. 1 pkt 1e: zadaniem IH jest „kontrola pojazdów,
  przedmiotów wyposażenia lub części (…) w zakresie uzyskania przez producenta potwierdzenia spełnienia wymagań
  technicznych, o których mowa w art. 70c [PoRD]”. Ustawa o recyklingu pojazdów, art. 28 ust. 2a: „Przepisów
  ust. 1 nie stosuje się do niektórych pojazdów specjalnych, o których mowa w przepisach wydanych na podstawie
  art. 70zm ust. 1 pkt 1 [PoRD]”. Oba brzmienia nadała ustawa DU/2012/1448 (art. 4 w wersji z DU/2013/700 oraz
  art. 7), w życiu od 22.06.2013. Wcześniej ust. 2a odsyłał do art. 68 ust. 19 pkt 1 PoRD, więc przy poprzedniej
  przebudowie homologacji odesłanie zaktualizowano.
- **Cel:** rozdziały 1a–1c działu III PoRD (art. 70a–70zm, homologacja) uchyliła ustawa o systemach homologacji
  pojazdów oraz ich wyposażenia (DU/2023/919, art. 72 pkt 6: „w dziale III uchyla się rozdziały 1a–1c”), w życiu
  od 1.07.2023. Ustawa ta nie zmienia ani ustawy o IH, ani ustawy o recyklingu i nie ma ogólnej reguły
  „ilekroć w przepisach jest mowa o art. 70a–70zm PoRD”.
- **Ocena:** od 1.07.2023 oba przepisy odsyłają do nieistniejących jednostek. Przy IH kompetencję trzeba
  rekonstruować z nowej ustawy. Przy recyklingu wyłączenie dla pojazdów specjalnych odsyła do rozporządzenia
  wydanego na nieistniejącej podstawie, więc jego zakres jest dziś niepewny. Tekst jednolity IH podaje adres
  PoRD „Dz. U. z 2024 r. poz. 1251”, a więc wydanie, w którym art. 70c już nie ma.

### 27. (drobne) Specustawa jądrowa art. 9 ust. 3 pkt 3 i specustawa drogowa art. 44 → ustawa o autostradach art. 21–37, uchylone 18.11.2011

- **Przepisy:** ustawa o inwestycjach w zakresie obiektów energetyki jądrowej (DU/2011/789, w życiu od 1.07.2011),
  art. 9 ust. 3: z dniem, gdy decyzja lokalizacyjna dla elektrowni jądrowej stanie się ostateczna, organy umarzają
  postępowania „w sprawie wydania decyzji: (…) 3) o której mowa w art. 21 ustawy (…) o autostradach płatnych oraz
  o Krajowym Funduszu Drogowym”. Specustawa drogowa (DU/2003/721, w życiu od 25.05.2003), art. 44: „W okresie
  obowiązywania niniejszej ustawy do lokalizacji autostrad oraz do nabywania nieruchomości pod autostrady nie
  stosuje się art. 21–37 ustawy o autostradach płatnych (…)”.
- **Cel:** rozdziały 4 i 5 ustawy o autostradach (art. 21–37: lokalizacja autostrad i nabywanie nieruchomości)
  uchyliła ustawa z 16.09.2011 (DU/2011/1387, art. 1 pkt 4), w życiu od 18.11.2011. Nie ma w niej przepisu
  przejściowego dla toczących się postępowań lokalizacyjnych (art. 2 dotyczy tylko umów koncesyjnych).
- **Ocena:** odesłanie w ustawie jądrowej stało się puste 4,5 miesiąca po jej wejściu w życie i pozostaje takie mimo
  19 późniejszych nowelizacji (ostatnia w życiu od 2.09.2026). W tekście z 2026 r. adres ustawy o autostradach jest „Dz. U. z 2025 r. poz. 561
  i 1014”. Wyłączenie w art. 44 specustawy drogowej wyłącza przepisy, których nie ma. Skutek praktyczny jest
  zerowy, ale oba przepisy są martwe.

### 28. Ustawa o PIT, art. 21 ust. 1 pkt 82a: zwolnienie dopłaty do świadczenia rodzicielskiego odsyła do „ust. 3a” w ustawach o ABW, SKW i CBA, przebudowanych 19.03.2025

- **Przepis** (brzmienie nadane ustawą DU/2023/641, w życiu od 26.04.2023): zwolnione są kwoty podwyższenia
  uposażenia do wysokości świadczenia rodzicielskiego „o których mowa w art. 136a **ust. 3a** ustawy […] o ABW
  oraz AW, art. 96a **ust. 3a** ustawy […] o SKW oraz SWW, art. 102a **ust. 3a** ustawy […] o CBA” (dla Policji, SG,
  PSP i SW nowelizacja z 2023 r. zmieniła już odesłania na „ust. 10”).
- **Historia:** ust. 3a (dopłata do poziomu świadczenia rodzicielskiego) dodała do ustaw o służbach ustawa
  DU/2015/1217 (od 1.01.2016) razem z pkt 82a w PIT. Późniejsze zmiany pkt 82a: KAS (DU/2016/1948), SOP
  (DU/2018/138), obrona Ojczyzny (DU/2022/655), DU/2023/641.
- **Zmiana celu:** ustawa z 6.12.2024 o zmianie Kodeksu pracy (DU/2024/1871, art. 32: 3 miesiące od ogłoszenia
  18.12.2024, czyli od 19.03.2025) nadała nowe brzmienie art. 136a ustawy o ABW, art. 96a ustawy o SKW (art. 16)
  i art. 102a ustawy o CBA (art. 15). Nie zmieniła PIT. Jedyne „podwyższa się do wysokości świadczenia
  rodzicielskiego” w DU/2024/1871 jest w nowym art. 102a CBA, teraz w **ust. 5**. Teksty ujednolicone ABW
  (stan 2026-11-09) i SKW (stan 2026-09-16, z nowym brzmieniem o „uzupełniającym urlopie macierzyńskim”) nie
  zawierają już frazy „świadczenia rodzicielskiego”.
- **Ocena:** od 19.03.2025 pkt 82a odsyła do nieistniejącego ust. 3a w trzech ustawach. Dla ABW i SKW dopłata
  zniknęła, więc zwolnienie straciło przedmiot. Dla CBA dopłata istnieje (ust. 5), ale literalnie wypadła ze
  zwolnienia. To ten sam wzorzec co #4 i #15: nowelizator przebudował przepisy o służbach, a odesłań
  w ustawie podatkowej nie ruszył.

### 29. Ustawa o PAN, art. 53 ust. 5: dyrektor instytutu zatrudniany „zgodnie z art. 89 ust. 1–3, 5–6 i 8”, a od 1.10.2018 art. 89 ma 7 ustępów o innej treści

- **Przepis** (brzmienie oryginalne, w życiu od 1.10.2010): „5. Jeżeli osoba powołana na dyrektora nie jest
  pracownikiem instytutu, Prezes Akademii nawiązuje z nią […] stosunek pracy na stanowisku pracownika naukowego
  zgodnie z art. 89 ust. 1–3, 5–6 i 8.” W 2010 r. art. 89 miał 9 ustępów: ust. 1–3 to profesor zwyczajny,
  nadzwyczajny i wizytujący, ust. 5 adiunkt, ust. 6 asystent, ust. 8 odstępstwo dla osób ze stopniem
  zagranicznym.
- **Zmiana celu:** ustawa wprowadzająca Prawo o szkolnictwie wyższym i nauce (DU/2018/1669, art. 127 pkt 42,
  od 1.10.2018 według art. 350) nadała art. 89 nowe brzmienie: ust. 1 profesor, 2 profesor instytutu, 3 adiunkt,
  4 asystent, **5 specjalista ds. aparatury (pracownik badawczo-techniczny)**, 6–7 odstępstwa. Ustępu 8 nie ma.
  Ta sama ustawa zmieniła w art. 53 ust. 3 i ust. 10 (pkt 21), a ust. 5 zostawiła.
- **Ocena:** od 1.10.2018 odesłanie obejmuje stanowisko badawczo-techniczne (ust. 5) w przepisie o „stanowisku
  pracownika naukowego”, pomija asystenta (teraz ust. 4) i wskazuje nieistniejący ust. 8. Intencja (stanowiska
  naukowe plus odstępstwo dla stopni zagranicznych) jest czytelna, ale tekst jej nie oddaje.

### 30. Ustawa o działalności leczniczej, art. 88 ust. 3a: dodatek 10–50% dla pracowników KOZZD w Gostyninie odsyła do art. 37 ust. 4a, którego nie ma od 15.07.2016

- **Przepis** (dodany ustawą o postępowaniu wobec osób z zaburzeniami psychicznymi stwarzających zagrożenie,
  DU/2014/24, art. 52 pkt 2, od 22.01.2014): „3a. Pracownikom podmiotu leczniczego, o którym mowa w **art. 37 ust.
  4a**, przysługuje oprócz składników wynagrodzenia […] dodatek w wysokości od 10% do 50% miesięcznego
  wynagrodzenia zasadniczego. Dodatek przysługuje pracownikom, którzy […] mają bezpośredni kontakt z osobami,
  wobec których sąd orzekł o umieszczeniu w tym podmiocie.”
- **Cel:** art. 37 ust. 4a, dodany tą samą ustawą (art. 52 pkt 1), dotyczył Krajowego Ośrodka Zapobiegania
  Zachowaniom Dyssocjalnym. Ustawa z 10.06.2016 o zmianie ustawy o działalności leczniczej (DU/2016/960, art. 1
  pkt 21, w życiu 14 dni od ogłoszenia 30.06.2016) zarządziła „ust. 3–5 otrzymują brzmienie” i podała tylko
  nowe ust. 3, 4 i 5. Ust. 4a mieści się w tym zakresie i zniknął. Tekst ujednolicony (stan 2026-07-28) nie
  wymienia KOZZD w ogóle, nawet jako „(uchylony)”. W DU/2016/960 słowo „Dyssocjalnym” nie pada.
- **Ocena:** od 15.07.2016 przepis płacowy opisuje uprawnionych przez nieistniejący ustęp. KOZZD nadal działa
  (ustawa DU/2014/24, art. 4–5: podmiot leczniczy, jednostka budżetowa MZ), więc dodatek ma desygnat
  faktyczny, ale nie tekstowy. Nie sprawdzałem, jak Ośrodek wypłaca dodatek w praktyce.

### 31. Ustawa o kierujących pojazdami, art. 51 ust. 4b → „ust. 3 pkt 1b”: poprawka przyszła jako zmiana nowelizacji, która już weszła w życie

- **Przepis** (dodany ustawą z 17.10.2025, DU/2025/1676, art. 4 pkt 11, w życiu dzień po ogłoszeniu 2.12.2025,
  czyli od 3.12.2025 według art. 22 pkt 1): „4b. Egzamin państwowy w zakresie prawa jazdy kategorii C, C+E, T,
  w części, o której mowa w **ust. 3 pkt 1b**, może być także przeprowadzany poza granicami administracyjnymi
  miasta […]”. Art. 51 ust. 3 ma pkt 1 (lit. a, b) i pkt 2. Pkt 1b nie było i nie ma.
- **Próba naprawy:** ustawa z 23.01.2026 (DU/2026/180, art. 4 pkt 1 lit. a, ogłoszona 17.02.2026, w życiu od
  18.02.2026 według art. 6 pkt 2): „w art. 4 [ustawy DU/2025/1676] w pkt 11 w art. 51 w ust. 4b wyrazy ‘ust. 3 pkt 1b’ zastępuje się
  wyrazami ‘ust. 3’”. Zmienia więc przepis zmieniający, który działał już od 3.12.2025, a nie samą ustawę
  o kierujących pojazdami.
- **Stan tekstu:** tekst ujednolicony Kancelarii Sejmu (stan 2026-11-20) nadal ma „ust. 3 pkt 1b”.
- **Ocena:** błędne odesłanie od 3.12.2025. Poprawkę wpisano w nowelizację, która w dniu jej wejścia w życie była
  już wykonana. W doktrynie taka zmiana jest uważana za bezskuteczną, ale tę ocenę zostawiam prawnikom. Fakt jest
  taki, że oficjalny tekst ujednolicony błędu nie uwzględnia.

### 32. Ustawa o transporcie drogowym, art. 39aa ust. 1b pkt 2: „przepisach wydanych na podstawie ust. 12” skopiowane z art. 39g (od 6.08.2026)

- **Przepis** (dodany ustawą z 29.05.2026 o zmianie ustawy o drogach publicznych, DU/2026/982, art. 4 pkt 2, w
  życiu 14 dni od ogłoszenia 22.07.2026): branżowe centrum umiejętności „może nie spełniać wymagań, o których
  mowa w **art. 39g** ust. 2 pkt 3 lit. d, jeżeli: […] 2) posiada urządzenie techniczne do symulowania jazdy
  w warunkach specjalnych, spełniające wymagania określone w przepisach wydanych na podstawie **ust. 12** […]”.
- **Źródło tekstu:** to dosłowna kopia art. 39g ust. 11, gdzie „ust. 12” to delegacja w tym samym artykule
  (art. 39g ust. 12: minister określi wymagania dla urządzenia z ust. 11 pkt 2). Przy kopiowaniu dopisano „art.
  39g” do pierwszego odesłania, a do drugiego nie. Art. 39aa ma ust. 1, 1a, 1b, 2–5.
- **Ocena:** błąd od pierwszego dnia. Intencja (art. 39g ust. 12) jest oczywista, skutek mały.

### 33. Ustawa o pomocy państwa w wychowywaniu dzieci, art. 23 ust. 3b: „osoby, o których mowa w ust. 2 pkt 2 lit. ca” zamiast art. 1 ust. 2 pkt 2 lit. ca (od 5.03.2026)

- **Przepis** (dodany ustawą z 23.01.2026 o wygaszeniu rozwiązań specustawy ukraińskiej, DU/2026/203, art. 13
  pkt 9, od 5.03.2026): „3b. Zakład Ubezpieczeń Społecznych może wzywać osoby, o których mowa w **ust. 2 pkt 2
  lit. ca**, ubiegające się o świadczenie wychowawcze […] do osobistego stawiennictwa […]”.
- **Cel:** art. 23 ust. 2 nie ma punktów. Lit. ca (cudzoziemcy z PESEL UKR) jest w **art. 1** ust. 2 pkt 2.
  Ustęp 3a, dodany tym samym punktem, pisze poprawnie „art. 1 ust. 2 pkt 2 lit. c–f”. Bliźniaczy przepis tej
  samej ustawy dla świadczeń rodzinnych (art. 28 ust. 8) też pisze poprawnie „art. 1 ust. 2 pkt 2 lit. ca”.
- **Ocena:** pominięte „art. 1” w przepisie, który daje ZUS uprawnienie do wezwań. Intencja jest jasna, błąd jest
  od dnia wejścia w życie.

### 34. Kodeks postępowania cywilnego, art. 598⁵ § 3 (sprawy z konwencji haskiej): „Przepisu art. 328 § 1¹ nie stosuje się”, a § 1¹ zniknął 7.11.2019

- **Przepis** (dodany ustawą DU/2018/416, od 27.08.2018): postanowienie o odebraniu osoby w sprawie z konwencji
  haskiej z 1980 r. „wymaga uzasadnienia, które sporządza się w terminie dwóch tygodni od dnia ogłoszenia […]
  Przepisu **art. 328 § 1¹** nie stosuje się.”
- **Cel w 2018 r.** (t.j. KPC DU/2018/1360): art. 328 § 1¹ pozwalał wygłosić uzasadnienie po ogłoszeniu sentencji
  i utrwalić je urządzeniem rejestrującym. Wyłączenie znaczyło: tu uzasadnienie zawsze pisemne.
- **Zmiana celu:** DU/2019/1469 (art. 1 pkt 109: „art. 328 i art. 329 otrzymują brzmienie”, w życiu po 3 miesiącach,
  od 7.11.2019) dał art. 328 tylko § 1–4 (wniosek o pisemne uzasadnienie). Art. 598⁵ nie był zmieniany.
- **Ocena:** od 7.11.2019 wyłączenie wskazuje przepis, którego nie ma. Nie sprawdzałem, czy możliwość wygłoszenia
  uzasadnienia przeniesiono w inne miejsce KPC. Jeśli tak, przepis haski jej już nie wyłącza.

### 35. Ustawa o służbie medycyny pracy, art. 10 ust. 3 pkt 2: adres „praktyki, o której mowa w art. 2 ust. 2 pkt 1 lit. c”, a od 1.07.2011 pkt 1 nie ma liter

- **Przepis:** zgłoszenie do wojewódzkiego ośrodka medycyny pracy zawiera „2) adres miejsca wykonywania
  praktyki, o której mowa w **art. 2 ust. 2 pkt 1 lit. c** i ust. 3 pkt 1, albo adres prowadzonej działalności […]”.
  Lit. c to byli „lekarze praktykujący indywidualnie” (tak już w oryginale z 1997 r., wtedy art. 2 ust. 3 pkt 1
  lit. c).
- **Zmiana celu:** ustawa o działalności leczniczej (DU/2011/654, art. 155 pkt 1, od 1.07.2011) nadała art. 2
  ust. 2 pkt 1 brzmienie bez liter („podmioty wykonujące działalność leczniczą…”). Ta sama ustawa zmieniła art. 10
  ust. 3 pkt 3 (pkt 3 zmiany), a pkt 2 zostawiła.
- **Ocena:** od 1.07.2011 wymóg treści zgłoszenia odsyła do nieistniejącej litery. Wzorzec jak #29: nowelizator
  zmienił sąsiedni punkt tego samego ustępu. Skutek praktyczny mały.

### 36. (drobne) Zakresy wychodzące poza ostatnią jednostkę i błędy oznaczeń, przeczytane w przeglądzie „sub_absent”

- **Ustawa o tachografach** (DU/2018/1480) art. 37 ust. 5: „Przepisy art. 21 ust. 8–13 stosuje się odpowiednio”.
  Art. 21 od uchwalenia ma 12 ustępów (sprawdzone w tekście ogłoszonym). Błąd od 3.09.2018.
- **Prawo farmaceutyczne** art. 37ai ust. 1f: „przepisy ust. 1b, 1e oraz 1h–1j”. Nowelizacja DU/2023/605 (ustawa
  o badaniach klinicznych) dodała naraz ust. 1a–1i. Ust. 1j nigdy nie było.
- **Prawo budowlane** art. 84ab pkt 1 (DU/2019/730, od 4.05.2019): „rejestrów […], o których mowa w art. 82b
  ust. 1 i 1a”. Rejestr dla terenów zamkniętych jest w art. 82b ust. 1 **pkt** 1a (tak od DU/2015/443). Brak „pkt”.
- **Prawo pocztowe** art. 37 ust. 4b (tarcza COVID, DU/2020/695): zawieszenie obowiązku pokwitowania odbioru
  przesyłki kurierskiej „wynikającego z art. 3 pkt 19 lit. e”. Lit. e usunęła DU/2022/2042 (od 4.11.2022), razem
  z samym obowiązkiem, więc wyjątek nie ma już przedmiotu. (To samo co D6 #81.)
- **Prawo komunikacji elektronicznej** (DU/2024/1221) art. 347 ust. 3: „W przypadku, o którym mowa w ust. 346
  ust. 3” zamiast „art. 346 ust. 3”. Literówka od 10.11.2024.
- **Wsparcie przedsięwzięć mieszkaniowych** art. 22a ust. 9 (DU/2022/2456, od 1.12.2022): wyłączenie „art. 8
  ust. 5–10”. Art. 8 w tekście z 2026 r. kończy się na ust. 9. Nie ustaliłem, czy ust. 10 kiedyś istniał.
- **Wspieranie restrukturyzacji przemysłowego potencjału obronnego** (DU/1999/932) art. 5a pkt 3: koszty „o których
  mowa w art. 7 ust. 5” ustawy offsetowej z 1999 r. (DU/1999/903). Ta ustawa jest uchylona od 30.07.2014
  (DU/2014/932), a w jej ostatnim tekście jednolitym (2013) art. 7 miał tylko ust. 1–3. To odesłanie do aktu
  uchylonego (klasa D2) i do nieistniejącej jednostki zarazem.
- **CIT** art. 15c ust. 16 pkt 13 → „art. 2 pkt 24” ustawy o pracowniczych programach emerytalnych. Art. 2 tej
  ustawy ma ustępy, chodzi o art. 2 ust. 1 pkt 24. Błąd oznaczenia.

### 37. Odesłania do Prawa działalności gospodarczej z 1999 r.: pomost z art. 86 przepisów wprowadzających SDG upadł 30.04.2018 i nic go nie zastąpiło

Ustawa z 1999 r. – Prawo działalności gospodarczej (DU/1999/1178, PDG) utraciła moc 21.08.2004 r. (niektóre
artykuły później, np. art. 53–56 z 31.12.2004, art. 7–7i w 2009–2011). Przepisy wprowadzające ustawę o swobodzie
działalności gospodarczej (DU/2004/1808) dały w art. 86 regułę ogólną: „Ilekroć w obowiązujących przepisach jest
mowa o przepisach ustawy […] – Prawo działalności gospodarczej, należy przez to rozumieć właściwe przepisy ustawy
o swobodzie działalności gospodarczej”. SDG (DU/2004/1807) uchylono art. 192 przepisów wprowadzających Prawo
przedsiębiorców (DU/2018/650) z dniem 30.04.2018. Ta ustawa nie ma podobnej reguły (sprawdzone w DU/2018/646,
DU/2018/649 i DU/2018/650: każde odesłanie do SDG zmieniała osobno, w kilkudziesięciu artykułach), a ISAP
oznacza DU/2004/1808 jako „uznany za uchylony” przez DU/2018/650. Od 30.04.2018 łańcuch PDG → SDG kończy się więc
na akcie uchylonym. Przypisy Kancelarii Sejmu w tekstach ujednoliconych nadal wskazują „Obecnie ustawa […]
o swobodzie działalności gospodarczej […] na podstawie art. 86”.

Odesłania w ustawach obowiązujących, które nikt nie przepiął na Prawo przedsiębiorców (DU/2018/646):

- **Ustawa o zwalczaniu nieuczciwej konkurencji** (DU/1993/211) art. 15 ust. 3: czynem nieuczciwej konkurencji
  jest utrudnianie dostępu do rynku „małym przedsiębiorcom, w rozumieniu ustawy […] – Prawo działalności
  gospodarczej” przez sprzedaż poniżej marży w sklepach powyżej 400 m². Definicja była w art. 54 PDG (do
  31.12.2004), potem przez art. 86 w art. 105 SDG; dziś odpowiednik to art. 7 ust. 1 pkt 2 Prawa
  przedsiębiorców, ale ustawa do niego nie odsyła. UZNK nowelizowano po 2018 r. czterokrotnie (DU/2018/1637
  art. 11, DU/2019/1649 art. 3, DU/2021/1655 nowy art. 15c, DU/2025/794), a art. 15 ust. 3 został bez zmian.
- **Ustawa o rolniczych badaniach rynkowych** (DU/2001/471) art. 2 pkt 3: „przedsiębiorca – przedsiębiorcę
  w rozumieniu ustawy […] – Prawo działalności gospodarczej”, od tekstu pierwotnego. To podmiot obowiązku z art. 4
  ust. 1 (nieodpłatne przekazywanie danych rynkowych). Nowelizacja DU/2026/1154 art. 3 (w życiu od 16.09.2026)
  dodała art. 11a: administracyjną karę pieniężną do trzykrotności przeciętnego wynagrodzenia za naruszenie
  właśnie art. 4 ust. 1. Nowa sankcja z 2026 r. opiera się więc na definicji z ustawy, której łańcuch odesłań
  urwał się w 2018 r. Definicji z art. 2 pkt 3 ta nowelizacja nie zmieniła.
- **Ustawa o ochronie baz danych** (DU/2001/1402) art. 5 pkt 5: ochrona baz danych, których producent „jest
  przedsiębiorcą w rozumieniu ustawy […] – Prawo działalności gospodarczej”. Ustawę zmieniano po 2018 r.
  (DU/2018/2339 w art. 8, DU/2024/1254 m.in. w art. 2), a art. 5 pkt 5 został bez zmian.
- **Ustawa o wykonywaniu Konwencji o zakazie broni chemicznej** (DU/2001/812) art. 7 ust. 4: do pozwoleń na
  związki z Wykazu 1 „stosuje się odpowiednio przepisy art. 16, art. 17 ust. 1 i 2, art. 18, art. 20, art. 21
  ust. 1–5, art. 22, art. 23 i art. 26” PDG, czyli przepisy o koncesjach. Tu odesłanie wskazuje konkretne
  artykuły, więc nawet reguła z art. 86 („właściwe przepisy”) wymagała ich odszukania w SDG. Po 2018 r. nie ma
  do czego odesłać.

Skutek praktyczny jest ograniczony, bo progi „małego przedsiębiorcy” i pojęcie przedsiębiorcy w Prawie
przedsiębiorców są zbliżone, a sądy i organy stosują odesłania dynamicznie lub per analogiam. Formalnie jednak
cztery obowiązujące ustawy definiują swój zakres przez akt, który od 2018 r. nie ma żadnego żyjącego następcy
w systemie, a jedna z nich (rolnicze badania rynkowe) dostała w 2026 r. sankcję opartą na tej definicji.

Odrzucone w tym przeglądzie (odesłania do PDG i SDG w ustawach bazowych, `data/units_pdf.jsonl`):
- **Ustawa o ochronie roszczeń pracowniczych** (DU/2006/1121) art. 8 ust. 1 pkt 6 (wykreślenie z EDG według art. 7–7i
  PDG lub SDG): pozostawiony celowo. DU/2018/650 art. 112 zmienił w tym samym ustępie pkt 4 i 5 i dodał pkt 7 dla
  CEIDG. Pkt 6 dotyczy dawnych wykreśleń.
- **Ustawy epizodyczne i pomocowe**, w których odesłanie dotyczy minionych zdarzeń: restrukturyzacja należności
  publicznoprawnych (DU/2002/1287 art. 2 pkt 1), pomoc publiczna dla przedsiębiorców o szczególnym znaczeniu
  dla rynku pracy (DU/2002/1800 art. 2 ust. 1), powódź 2010 (DU/2010/835 art. 39 ust. 1, DU/2010/992 art. 1
  ust. 1), DU/2013/1291 art. 3 ust. 1a („w latach 2015–2017”).
- Odesłania w nowelizacjach (przepisy zmieniające) pominięte z założenia.

### 38. Kodeks pracy, art. 138 § 5: praca w ruchu ciągłym odsyła do „art. 130 § 2 zdanie drugie”, uchylonego 30.11.2006

- **Przepis wskazujący** (dodany ustawą z 14.11.2003, DU/2003/2081, w życiu od 1.01.2004; brzmienie bez zmian,
  tekst ujednolicony 2026-11-18): „§ 5. Przepisy art. 130 § 2 zdanie drugie i § 3 stosuje się odpowiednio.”
- **Cel:** art. 130 § 2 w brzmieniu z 2004 r. miał dwa zdania. Zdanie drugie brzmiało: „Jeżeli jednak w tygodniu
  obejmującym siedem dni od poniedziałku do niedzieli, wystąpią dwa święta w inne dni niż niedziela, obniżenie
  wymiaru czasu pracy o 8 godzin następuje tylko z tytułu jednego z tych świąt.” Uchyliła je ustawa z 18.10.2006
  (DU/2006/1587, art. 1 pkt 1: „w art. 130 w § 2 uchyla się zdanie drugie”), w życiu od 30.11.2006. Ta ustawa nie
  zmieniła art. 138.
- **Stan dziś:** art. 130 § 2 ma jedno zdanie. Kancelaria Sejmu w tekście ujednoliconym oznacza odesłanie
  w art. 138 § 5 przypisem 6 („Zdanie drugie uchylone przez art. 1 pkt 1 ustawy z dnia 18 października 2006 r.”),
  ale samego przepisu nikt nie poprawił przez 20 lat, mimo kilkudziesięciu nowelizacji Kodeksu pracy.
- **Skutek:** odesłanie do treści, której nie ma. Tekst sugeruje, że w ruchu ciągłym nadal działa ograniczenie
  „jedno święto na tydzień”, uchylone w 2006 r. dla wszystkich pracowników. Wskazane przez model SubQ Savant
  w pilocie D6 (cały Kodeks pracy w jednym zapytaniu, `results/d6/`), przeczytane i potwierdzone ręcznie. Nasz
  detektor D3 nie schodzi do poziomu zdań, więc tego nie widział.

### 39. Kodeks wyborczy, art. 229: okręgowa komisja stosuje „odpowiednio” art. 69 § 3, uchylony 31.03.2023

- **Przepis wskazujący** (tekst ujednolicony 2026-10-08): „Przepisy art. 69 § 3 i 3a, art. 71, art. 73
  i art. 228 stosuje się odpowiednio.” Przy „§ 3” Kancelaria Sejmu daje przypis 8: „Uchylony przez art. 1 pkt 49
  lit. b ustawy z dnia 26 stycznia 2023 r. o zmianie ustawy – Kodeks wyborczy oraz niektórych innych ustaw
  (Dz. U. poz. 497), która weszła w życie z dniem 31 marca 2023 r.”
- **Cel:** art. 69 § 3 brzmiał: „Obwodowa komisja wyborcza ustala wyniki głosowania w obwodzie odpowiednio do
  przeprowadzanych wyborów.” DU/2023/497 (art. 1 pkt 49) przeniosła tę treść do § 1 („…ustala wyniki głosowania
  w obwodzie odpowiednio do przeprowadzanych wyborów”) i uchyliła § 3. Ta sama ustawa zmieniała art. 229
  w zdaniu drugim (wyrazy „ds. ustalenia wyników”), ale zdania trzeciego nie poprawiła.
- **Skutek:** odesłanie do uchylonej jednostki. Treść łatwo odtworzyć (jest w § 1), więc szkoda praktyczna jest
  mała, ale to czysty przypadek D3: nowelizacja przenosi treść i nie poprawia odesłań do starego miejsca.
  Wskazane przez SubQ Savant (D6, druga fala), przeczytane w tekście ujednoliconym i w DU/2023/497.

### 40. Kodeks spółek handlowych, art. 594 § 1 pkt 2: przestępstwo „nieprowadzenia księgi akcyjnej zgodnie z art. 341 § 1”, uchylonym tą samą ustawą (od 1.03.2021; naprawa od 18.02.2027)

- **Przepis wskazujący:** art. 594 § 1 pkt 2 w brzmieniu nadanym ustawą z 30.08.2019 (DU/2019/1798, art. 1
  pkt 52), w życiu od 1.03.2021: „nie prowadzi księgi udziałów zgodnie z przepisami art. 188 § 1 albo nie prowadzi
  księgi akcyjnej zgodnie z art. 341 § 1, albo dopuszcza do nieprowadzenia rejestru akcjonariuszy…”.
- **Cel:** ta sama ustawa (art. 1 pkt 16) „uchyla się art. 341 i art. 342”: dematerializacja akcji zniosła
  księgę akcyjną. Odesłanie było więc martwe od pierwszego dnia (bornDead), w przepisie karnym.
- **Stan dziś:** tekst ujednolicony (2026-11-05) ujmuje wyrazy „albo nie prowadzi księgi akcyjnej zgodnie
  z art. 341 § 1,” w nawias kwadratowy; zmianę w pkt 2 wprowadza ustawa DU/2026/176, w życiu od 18.02.2027.
  Wada trwała prawie 6 lat i jest już naprawiona w ustawie, która czeka na wejście w życie.
- **Skutek:** znamię typu czynu zabronionego odsyła do obowiązku, którego nie ma; ta alternatywa jest
  niewykonalna. Wskazane przez SubQ Savant, przeczytane w DU/2019/1798 i w tekście ujednoliconym.

### 41. Kodeks wyborczy, art. 18a § 3 pkt 11: „wniosku, o którym mowa w § 19a” zamiast w art. 19a

- **Przepis** (art. 18a dodany ustawą DU/2023/497, art. 1 pkt 15; ta część weszła w życie w terminie
  z komunikatu Prezesa Rady Ministrów o Centralnym Rejestrze Wyborców): część B rejestru (obywatele UE) obejmuje
  „11) informację o obwodzie głosowania właściwym zgodnie z adresem stałego zamieszkania wskazanym we wniosku,
  o którym mowa w § 19a”.
- **Cel:** art. 18a ma § 1–5, § 19a nie istnieje. Ten sam § 3 w pkt 7 odsyła poprawnie („wniosku w trybie
  określonym w art. 19a”), a art. 19a dodała ta sama ustawa (pkt 17). Literówka w ustawie, a nie w tekście
  ujednoliconym: identyczne brzmienie jest w DU/2023/497.
- **Skutek:** treść da się odtworzyć bez wątpliwości, ale to odesłanie do jednostki, która nigdy nie istniała
  (never_existed, zamierzone: art. 19a).

### 42. (drobne) Kodeks spółek handlowych, art. 630 i 631: odesłania do art. 632, uchylonego 25.09.2003

- Art. 630 każe przy odesłaniach do przepisów Kodeksu handlowego o rejestrze, firmie i prokurze stosować
  „przepis art. 632”; art. 631 uchyla Kodeks handlowy „z uwzględnieniem przepisu art. 632”. Art. 632 (przepisy
  o firmie i prokurze z Kodeksu handlowego pozostają w mocy do czasu nowej regulacji) uchyliła ustawa
  z 14.02.2003 (DU/2003/408, art. 6), która przeniosła firmę i prokurę do Kodeksu cywilnego. Art. 631 jest
  wyczerpany (zadziałał 1.01.2001), ale art. 630 nadal formalnie odsyła donikąd. Wada drobna, przepis końcowy.

### 43. Prawo energetyczne, art. 52 ust. 2 pkt 3: cel „uprawnień, o których mowa w art. 9e ust. 3 i art. 9o ust. 3”, a oba artykuły nie obowiązują od 2015–2016

- **Przepis** (dodany ustawą DU/2015/151, w życiu od 12.02.2015): producenci i importerzy urządzeń OZE
  „zapewniają w dokumentacji technicznej […] spełnienie wymagań wynikających z europejskich norm […] w celu
  skorzystania z uprawnień, o których mowa w art. 9e ust. 3 i art. 9o ust. 3”.
- **Cel:** art. 9e (świadectwa pochodzenia energii z OZE) utracił moc 1.07.2016 (art. 222 ustawy o OZE,
  DU/2015/478, w brzmieniu po przesunięciu terminu). Art. 9o (świadectwa pochodzenia biogazu rolniczego) uchyliła
  ta sama ustawa o OZE (art. 179 pkt 11, w życiu od 4.05.2015). System świadectw przeniesiono do ustawy o OZE,
  a art. 52 ust. 2 pkt 3 nie dostosowano. Tekst ujednolicony (2026-12-01): „Art. 9e. (utracił moc)”,
  „Art. 9o. (uchylony)”.
- **Skutek:** sam obowiązek dokumentacyjny działa, ale wskazany w przepisie cel prowadzi do jednostek, których
  nie ma od ponad 10 lat. Wskazane przez SubQ Savant (D6, fala 4), przeczytane w DU/2015/151, DU/2015/478 i tekście
  ujednoliconym.

### 44. Ustawa o obronie Ojczyzny, art. 232 ust. 1: „art. 228 ust. 1 pkt 1 i 6”, a pkt 6 uchylono 12.08.2025

- **Przepis** (od uchwalenia, DU/2022/655, w życiu od 23.04.2022): „W przypadku uchylenia orzeczenia albo wyroku,
  o których mowa w art. 226 pkt 11–15 albo art. 228 ust. 1 pkt 1 i 6, […] ulegają uchyleniu skutki tego
  orzeczenia albo decyzji”.
- **Cel:** art. 228 ust. 1 pkt 6 (skazanie na karę ograniczenia wolności, pozbawienia wolności lub aresztu
  wojskowego) uchyliła ustawa z 25.06.2025 (DU/2025/1014, art. 1 pkt 29 lit. b, w życiu od 12.08.2025), która
  w tym samym punkcie przeniosła treść do nowego brzmienia pkt 1. Art. 232 ust. 1 nie zmieniono. To samo dotyczy
  zakresu „pkt 1, 2 i 6–10” w art. 105 ust. 5 (zwrot kosztów nauki), ale zakresy z uchyloną jednostką
  traktujemy jako przyjętą technikę.
- **Skutek:** treść da się odtworzyć (skazania z dawnego pkt 6 obejmuje dziś pkt 1), ale odesłanie do pkt 6
  jest puste. Wada drobna, typowy brak przeglądu odesłań przy scalaniu jednostek.

### 45. (drobne) Ustawa o OZE, art. 47 ust. 9: „praw majątkowych, o których mowa w ust. 8 pkt 1 oraz pkt 3”, a pkt 3 uchylono 1.10.2023

- **Przepis** (ust. 8 pkt 3 i ust. 9 dodane ustawą DU/2016/925, w życiu od 1.07.2016): średnioważone ceny praw
  majątkowych z ust. 8 pkt 1 oraz pkt 3 dotyczą realizacji obowiązku w zakresie art. 59 pkt 2.
- **Cel:** ust. 8 pkt 3 (świadectwa pochodzenia biogazu rolniczego) uchyliła ustawa DU/2023/1762 (art. 1 pkt 50,
  w życiu od 1.10.2023); ust. 9 pozostał bez zmian. Część „oraz pkt 3” jest pusta, część „pkt 1” działa.

### 46. Prawo oświatowe, art. 122 ust. 8 pkt 2: dofinansowanie „w wysokości, o której mowa w ust. 3 pkt 1”, a od 13.07.2025 ust. 3 nie ma punktów

- **Przepis** (ust. 8 w brzmieniu ustawy z 21.11.2024, DU/2024/1933, w życiu od 11.01.2025): gdy pracodawca ma
  kwalifikacje, a młodociany ukończył naukę zawodu, przystąpił do egzaminu i **nie zdał**, dofinansowanie przysługuje
  „w wysokości, o której mowa w ust. 3 pkt 1”.
- **Cel:** ta sama ustawa z 2024 r. podzieliła ust. 3 na pkt 1 (75 % kwoty za okres kształcenia i przystąpienie do
  egzaminu) i pkt 2 (reszta za zdany egzamin); ust. 8 pkt 2 dawał więc 75 %. Ustawa deregulacyjna z 21.05.2025
  (DU/2025/769, art. 23, w życiu od 13.07.2025) nadała ust. 3 nowe brzmienie bez punktów: 100 % za okres kształcenia
  i przystąpienie do egzaminu. Ust. 8 pkt 2 nie zmieniono.
- **Skutek:** wysokość dofinansowania przy niezdanym egzaminie wskazuje jednostkę, której nie ma. Jeśli czytać ją
  jako cały ust. 3, pracodawca dostaje 100 %, tak samo jak przy zdanym egzaminie, a rozróżnienie z ust. 8 traci sens.
  Przepis dotyczy środków Funduszu Pracy wypłacanych co roku tysiącom pracodawców.

### 47. Prawo bankowe, art. 10 ust. 2: kontrola wewnętrzna „o której mowa w art. 9c ust. 2 pkt 3 i art. 9d ust. 2”, a art. 9d uchylono 7 tygodni po dodaniu odesłania

- **Przepis** (ust. 2 dodany ustawą z 25.06.2015 o zmianie ustawy o bankach spółdzielczych, DU/2015/1166, w życiu od
  13.09.2015): w bankach uczestniczących w systemie ochrony kontrola wewnętrzna z art. 9c ust. 2 pkt 3 i art. 9d ust. 2
  jest wykonywana na zasadach z umowy systemu ochrony.
- **Cel:** art. 9d (i 9e) uchyliła ustawa z 5.08.2015 o nadzorze makroostrożnościowym (DU/2015/1513, w życiu od
  1.11.2015), która przebudowała system kontroli wewnętrznej w art. 9c. Dwie ustawy uchwalone w odstępie sześciu
  tygodni nie zostały skoordynowane. Ta sama ustawa DU/2015/1166 wpisała identyczne odesłanie do ustawy o bankach
  spółdzielczych; przetrwało tam do dziś (D3 #52).
- **Skutek:** część „art. 9d ust. 2” jest pusta od 2015 r.; część „art. 9c ust. 2 pkt 3” (komórka audytu
  wewnętrznego) działa.

### 48. (drobne) Ustawa o świadczeniach opieki zdrowotnej, art. 106 ust. 10 pkt 5: obowiązki „o których mowa w art. 20 i art. 21”, a art. 21 uchylono 1.09.2020

- Rada oddziału wojewódzkiego NFZ monitoruje wykonywanie przez świadczeniodawców obowiązków z art. 20 i 21.
  Art. 21 uchyliła ustawa DU/2020/1493 (art. 1 pkt 8, w życiu od 1.09.2020). Część „art. 20” działa.

### 49. (duplikat #2) Prawo o ruchu drogowym, art. 131 ust. 2 pkt 2: rozporządzenie o współdziałaniu Żandarmerii Wojskowej z Policją „w sprawach, o których mowa w art. 130 ust. 1”, a art. 130 uchylono 4.06.2018 (poprawione 12.12.2026)

- **Przepis:** minister obrony narodowej określi w rozporządzeniu „2) warunki i tryb współdziałania Żandarmerii
  Wojskowej z Policją w sprawach, o których mowa w art. 130 ust. 1”.
- **Uwaga 12.12.2026:** ta sama wada co #2 (druga ścieżka wykrycia); liczona raz. Data i numer punktu poprawione:
  art. 130 uchylił art. 125 pkt 13 ustawy DU/2011/151, w życiu od 4.06.2018 (art. 139 pkt 3), nie 19.01.2013.
- **Cel:** art. 130 uchyliła ustawa DU/2011/151 (art. 125 pkt 13, w życiu od 4.06.2018, reforma uprawnień do
  kierowania). Upoważnienie ustawowe nadal odsyła do uchylonego przepisu, więc zakres spraw, dla których minister ma
  określić współdziałanie, jest pusty. Brzmienia art. 131 ust. 2 przed 2013 r. nie sprawdzaliśmy (citing_since
  nieustalone).

### 50. Prawo farmaceutyczne, art. 78 ust. 1 pkt 8: hurtownia przechowuje „dokumenty, o których mowa w pkt 6”, a pkt 6 uchylono 1.01.2017

- **Przepis:** obowiązkiem hurtowni jest „8) przechowywanie dokumentów, o których mowa w pkt 6, oraz danych
  zawartych w ewidencji, o której mowa w pkt 7, przez okres 5 lat”.
- **Cel:** pkt 6 uchyliła ustawa z 9.04.2015 (DU/2015/788, art. 1 pkt 6 lit. a tiret pierwsze); ten fragment wszedł
  w życie 1.01.2017 (wyjątek w przepisie o wejściu w życie). Tekst ujednolicony sam to odnotowuje w odnośniku.
- **Skutek:** pięcioletni obowiązek przechowywania dotyczy dziś tylko ewidencji z pkt 7; część o dokumentach jest
  pusta, a sankcje za naruszenie obowiązków hurtowni odnoszą się do całego pkt 8.

### 51. Prawo farmaceutyczne, art. 116 ust. 2: laboratoria kontroli jakości leków wykonują „zadania, określone w art. 65 ust. 8”, a art. 65 ust. 8 uchylono 1.05.2007

- **Przepis:** w skład wojewódzkiego inspektoratu farmaceutycznego wchodzą laboratoria kontroli jakości leków
  „wykonujące zadania, określone w art. 65 ust. 8”.
- **Cel:** art. 65 ust. 8 uchyliła ustawa z 30.03.2007 (DU/2007/492, art. 1 pkt 67 lit. c, w życiu od 1.05.2007).
  Kancelaria Sejmu odnotowuje to w odnośniku przy samym odesłaniu w art. 116 ust. 2. Ustawodawca od prawie 20 lat
  nie zmienił przepisu, choć jego zadania dla laboratoriów nie mają już podstawy w art. 65.

### 52. Ustawa o funkcjonowaniu banków spółdzielczych, art. 22i ust. 4: kontrola wewnętrzna „o której mowa w art. 9c ust. 2 pkt 3 i art. 9d ust. 2 ustawy – Prawo bankowe” (bliźniak #47)

- Ten sam przepis co D3 #47, wpisany tą samą ustawą DU/2015/1166 (w życiu od 13.09.2015) do ustawy o bankach
  spółdzielczych (DU/2000/1252): banki w systemie ochrony powierzają organowi zarządzającemu systemem czynności
  kontroli wewnętrznej z art. 9c ust. 2 pkt 3 i art. 9d ust. 2 Prawa bankowego.
- Art. 9d Prawa bankowego uchylono 1.11.2015 (DU/2015/1513). Tekst jednolity Kancelarii Sejmu (stan 2026-05-15)
  ma przy tym odesłaniu odnośnik „Uchylony przez art. 68 pkt 10 ustawy z dnia 5 sierpnia 2015 r. […]”. Redakcja
  wie o wadzie, ustawodawca jej od 11 lat nie usunął.

## Odrzucone po weryfikacji

- Przegląd flag „brak celu” z `tools/d3_missing_check.py` (art_absent, w obrębie jednej ustawy). Odrzucone:
  - **Przepisy przejściowe, które wygasły:** komercjalizacja art. 63 ust. 5 → art. 49 ust. 4 (bieg terminu od
    wejścia ustawy w życie); transport kolejowy art. 77 → art. 27 ust. 6 (stosowanie od akcesji do UE); polityka
    rozwoju art. 52 → art. 24 (NSRO 2007–2013); finansowanie zadań oświatowych art. 109–110 → art. 53 ust. 4–5
    (kwoty na lata 2018–2022); banki spółdzielcze art. 35a ust. 7 → art. 22s ust. 1 (fundusz restrukturyzacji
    zlikwidowany najpóźniej 31.12.2021; art. 22s istniał, DU/2015/1166).
  - **Artefakty parsera:** KSC art. 62 ust. 3 → art. 62a (nagłówek „Art. 62a 1.” bez kropki); biokomponenty
    art. 31d „art. 28b, art. 28b” (w tekście 28b¹, zgubiony indeks górny); zaopatrzenie emerytalne funkcjonariuszy
    art. 13 ust. 1 pkt 6 lit. a i art. 18b → art. 11g (odesłanie do ustawy o kontroli skarbowej, nazwanej na końcu
    wyliczenia; dotyczy historycznych okresów zatrudnienia).
  - **Błędne przypisanie przez parser (odesłanie do własnej ustawy, nazwa obcej ustawy tylko przy ostatnim
    elemencie):** sądy wojskowe art. 37 § 4 pkt 3 („art. 23a § 4 [USW] lub art. 42a § 3 [USP]”); wsparcie
    przedsięwzięć mieszkaniowych art. 7 ust. 1 (własne art. 13b–13c) i art. 22d ust. 3 (własny art. 7a);
    Ordynacja art. 119zzl § 3 (własny art. 119a); świadczenia opieki zdrowotnej art. 43a–43b (własne art. 43–46).
  - **Przepisy przejściowe:** zapasy ropy art. 72–73, spółdzielnie socjalne art. 28, kierujący pojazdami art. 130
    i 137. **Indeks górny:** Polski Instytut Ekonomiczny art. 15 („775” = 77⁵ KP).
  - **Odesłania do uchylonej ustawy Prawo działalności gospodarczej (1999):** broń chemiczna art. 7 ust. 4,
    restrukturyzacja należności art. 2, pomoc publiczna dla przedsiębiorców art. 2. To osobna klasa (cały akt
    uchylony), do przeglądu w D2 razem z klauzulami „ilekroć”.
  - **Odesłanie eliptyczne:** zakwaterowanie Sił Zbrojnych art. 51 ust. 1 pkt 4: „osobie, o której mowa w art. 12”
    (brzmienie z ustawy o obronie Ojczyzny, DU/2022/655). Z kontekstu chodzi o art. 12 ustawy o weteranach (SKW,
    SWW, pracownicy wojska), a nie o własny art. 12 z uchylonego rozdziału 3. Brakuje „tej ustawy”, co jest
    niestarannością redakcyjną, ale nie wiszącym odesłaniem. Nie liczę tego.
- Karta Nauczyciela art. 1 ust. 1a (uchylony ustawą DU/2011/887 od 1.01.2012) jest cytowana 10 razy w art. 107–111
  ustawy o SIO z 15.04.2011, a art. 109 ust. 2 SIO cytuje art. 13 ust. 2 pkt 2 lit. a ustawy o informatyzacji.
  To rozdział 13 „Przepisy przejściowe i końcowe” (bazy danych za lata 2012–2018). Odesłania były poprawne
  w chwili uchwalenia, a przepisy wygasły, więc to nie jest wada.

- PoRD art. 100al ust. 1, „art. 100ag–100ak”: art. 100ag istniał i został uchylony (tekst z 2021 r.:
  „Art. 100ag. (uchylony)”). Zakres zaczynający się od uchylonej jednostki nie jest błędem. Ciekawostka: obecny
  PDF ISAP w ogóle nie pokazuje art. 100ag.
- Ustawa o organizacji rynku rybnego art. 24 ust. 3a (z 2015 r.) → „zawiadomienie, o którym mowa w art. 46 § 4
  KPA”. Art. 46 § 3–10 KPA uchyliła ustawa o doręczeniach elektronicznych (DU/2020/2320, art. 61 pkt 12), ale jej
  art. 158 ust. 1 każe do czasu objęcia podmiotu obowiązkiem e-doręczeń stosować „art. 46 § 4–9 [KPA] w brzmieniu
  dotychczasowym”. Desygnat przejściowo istnieje, więc to nie jest wada (do ponownego sprawdzenia po 2029 r.).
- Odesłania do zakresów, w których uchylony jest tylko pierwszy albo ostatni element (UOKiK art. 105a ust. 3–5,
  fundusz sołecki art. 5 ust. 5–11, prawa konsumenta art. 39 ust. 1 pkt 10–20), nie są wadą. Tak samo odesłania
  w ustawach jednorazowych lub wygasłych (preferencyjny zakup węgla 2022, jednorazowe świadczenia dla emerytów i rencistów z 2019 i 2021 r.) i w regułach
  „uznaje się” dla podmiotów sprzed zmiany (LGD z ustawy z 2007 r.).
- Kodeks karny art. 197 § 3 pkt 2 (uchylony) w ustawie o przeciwdziałaniu zagrożeniom przestępczością na tle
  seksualnym art. 6 ust. 2: przepis mówi o „kwalifikacji prawnej przyjętej w orzeczeniu”, więc odesłanie do dawnej
  numeracji jest celowe (obejmuje dawne wyroki). Tak samo lista przestępstw z ustawy o giełdach towarowych (art. 56a)
  w ustawie o niekaralności.
- Specjalny zasiłek opiekuńczy (świadczenia rodzinne art. 16a, uchylony 1.01.2024) w ustawie o ekonomii społecznej:
  ustawa o świadczeniu wspierającym (DU/2023/1429) zostawiła dotychczasowym uprawnionym prawo do SZO, więc
  desygnat istnieje.
- Ustawa o systemie monitorowania i kontrolowania jakości paliw, art. 35a–35c i 37a → art. 30b (Narodowy Cel
  Redukcyjny), uchylony z rozdziałem 2a przez DU/2025/303 (art. 4 pkt 3, od 1.04.2025). To celowe wygaszanie:
  art. 18 tej ustawy „Obowiązek, o którym mowa w art. 30b ust. 1 i 2 […], wykonuje się po raz ostatni za rok
  2024”, art. 37a rozlicza opłatę zastępczą za lata 2021–2024, a przepisy o karach (art. 35a pkt 7, 35b, 35c)
  uchyla art. 4 pkt 4–8 dopiero od 1.01.2030 (art. 24 pkt 6), z art. 19 („przepisy dotychczasowe”).
- Prawo bankowe art. 28 ust. 3 → art. 336 § 1 i 2 KSH (uchylony przez DU/2019/1798 art. 1 pkt 13, według ELI od
  1.03.2021). Wyłączenie nieistniejącego przepisu nie ma skutku, a cały art. 28 uchyla ustawa DU/2026/176 od
  18.02.2027 (nota ISAP). Ustawa o PKP art. 17 ust. 3 → KSH 336: jednorazowe utworzenie spółek w 2001 r.

- Przegląd flag „sub_absent” (42 wiersze `data/flags/d3_missing_check.jsonl`, 2026-12-10). Poza #28–36 odrzucone:
  - **Artefakty parsera:** KPC art. 174 → art. 69 § 1 (odesłanie wewnątrz KPC źle przypisane); FUS art. 38a ust. 6
    (istnieje, parser zgubił po wzorze); drogowe spółki specjalnego przeznaczenia art. 9 ust. 3 „pkt 7–8a”
    odczytane jako „78a”; ochrona morza art. 26 pkt 1 lit. c (istnieje, brak spacji przed „c)”); KC art. 359 § 2¹
    (indeks górny odczytany jako „21”); ustawa o rachunkowości art. 56 ust. 2a pkt 3 („ust. 7 pkt 4” załącznika nr 1).
  - **Odesłania eliptyczne albo do aktu UE, źle przypisane:** PIORiN art. 37 ust. 1 („art. 1 ust. 2 lit. b
    rozporządzenia 2017/625”); ochrona cudzoziemców art. 110f ust. 2 (ustawa o ewidencji ludności nazwana w ust. 1);
    gry hazardowe art. 145 pkt 1 (art. 21 ust. 1 pkt 6 zmienianej ustawy); termomodernizacja i remonty
    art. 11d ust. 7d (w odesłaniu do świadczeń rodzinnych „oraz pkt 3” dotyczy art. 23b ust. 1); instytuty badawcze art. 18 ust. 8 pkt 1
    (własny art. 21 ust. 6); nadzór nad rynkiem finansowym art. 5 ust. 2a (własny art. 4 ust. 1 pkt 6a); amnestia
    1989 → stary Kodeks karny; Prawo wekslowe (przedwojenne „ust.” = akapit).
  - **Przepisy przejściowe, które wygasły albo odsyłają do brzmienia z chwili uchwalenia:** komercjalizacja 1996
    art. 57 (6 miesięcy); napoje spirytusowe art. 48 (3 miesiące od 2006 r.); NAWA art. 46 (pierwszy skład Rady,
    2017); COVID art. 31y ustawy DU/2020/374 → Ordynacja art. 86a § 1 pkt 10 i 12 (definicje przeniesione później
    do § 2, termin do 30.06.2020); DU/2021/2314 art. 12 → świadczenia rodzinne art. 17 ust. 5 pkt 1 lit. a
    (brzmienie sprzed reformy 2024); PIT art. 30 ust. 1 pkt 13 → art. 14 ustawy o modernizacji SZ („pominięty”).
