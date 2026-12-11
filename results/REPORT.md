# Raport: martwe odesłania, martwe delegacje i nieaktualne statusy w polskim prawie

Stan na 10.12.2026. Repozytorium prywatne. O publikacji decyduje właściciel.

## W skrócie

Sprawdziliśmy maszynowo obowiązujące ustawy i rozporządzenia z Dziennika Ustaw (teksty z ISAP i API ELI Sejmu)
pod kątem pięciu rodzajów usterek. Każdą flagę przeczytał człowiek, zanim trafiła do raportu. Większość flag
okazuje się artefaktem parsera albo przypadkiem uratowanym przez przepis przejściowy. Wynik:

| klasa | co to jest | potwierdzone | szczegóły |
|---|---|---|---|
| D3/D2 | przepis ustawy odsyła do przepisu uchylonego albo nieistniejącego | **52** (w tym 2 słabsze, 12 drobnych, 1 historyczne; #36 i #37 zbiorcze) | `d3_findings.md` |
| D5 | ustawa każe wydać rozporządzenie, a obowiązującego nie ma | **20** (w tym 7 słabszych) | `d5_findings.md` |
| D1 | rozporządzenie straciło podstawę ustawową, a ISAP pokazuje je jako obowiązujące | **22** (w tym 1 przypadek koordynacji ustaw) | `d1_triage.md` |
| D6 | wada widoczna z samego tekstu kodeksu (odesłanie do jednostki o innej treści, luka, brak koordynacji nowelizacji) | **34** (w tym 14 drobnych; 36 kodeksów i ustaw przeczytanych przez SubQ Savant) | `d6_findings.md` |
| M1 | metadane ISAP („Podstawa prawna z art.”) niezgodne z preambułą rozporządzenia | **50** (od 2000 r.) | `m1_isap_metadata.md` |
| D4 | metadane ELI: data wejścia w życie niezgodna z tekstem aktu; status „obowiązujący” mimo relacji „uznany za uchylony” | **39** dat + **2** statusy (oraz 66 sprzeczności redakcyjnych) | `d4_findings.md` |

Każde znalezisko z D3, D5 i D1 jest też zapisane w Lean 4. Jądro Lean sprawdza (`decide`) na danych z ELI, że
na dzień 10.12.2026 odesłanie wisi, luka trwa albo rozporządzenie nie ma żywej podstawy. Sprawdza też, od kiedy
tak jest.

Nie twierdzimy, że te usterki są nieznane.

## Jak to działa

1. **Dane.** Korpus Markdown ustaw z repozytorium Lexifina (CC0), uzupełniony tekstami PDF z ISAP (jednolite
   i pierwotne) oraz metadanymi API ELI: statusy, daty, akty zmieniające, podstawy prawne rozporządzeń.
   Wszystko w cache, przy pobieraniu najwyżej ok. 5 zapytań na sekundę.
2. **Detektory deterministyczne** (Python, bez modeli):
   - parser cytatów („art. 22b ust. 21 pkt 1, 2 i 4–6”) przypisuje każde odesłanie do jednostki docelowej
     w akcie docelowym;
   - D1 porównuje podstawę rozporządzenia z obecnym tekstem ustawy;
   - D5 zbiera upoważnienia „określi, w drodze rozporządzenia” i szuka wydanych na ich podstawie aktów;
   - D7 szuka przepisów przejściowych „zachowują moc” i sprawdza, co stało się po upływie terminu.
3. **Triage.** Lokalny Qwen (bez kosztów) i Jev (TypeSafe, dotąd ok. 5 centów) odsiewają oczywiste artefakty
   i klasyfikują upoważnienia (obligatoryjne, fakultatywne, jednorazowe).
4. **Weryfikacja ręczna.** Czytanie przepisu, historii nowelizacji (która ustawa i od kiedy) i przepisów
   przejściowych. Odrzucenia są zapisane z uzasadnieniem w plikach wyników, np. 78 pozycji w tabeli D2.
5. **Lean 4** (`lean/PlLaw/`).
   - Model: akty, jednostki, stany w czasie, pomosty przejściowe.
   - Twierdzenia ogólne, np. „odesłanie martwe od urodzenia bez pomostu wisi każdego dnia od wejścia w życie”
     albo „prowizorium ustawowe bez rozporządzenia trwa bez końca”.
   - Twierdzenie dla każdego znaleziska.

## Najciekawsze znaleziska

1. **Ustawa o Krajowym Centrum Przetwarzania Danych, art. 34 ust. 8.**
   - Przepis wyłącza „art. 281 ust. 1” Prawa wodnego, a powinien art. 261 ust. 1. Sześć bliźniaczych specustaw
     ma tu 261.
   - Skutek: wyłączenie opłaty rocznej za grunty pod wodami nie działa od dnia uchwalenia.
   - Ta sama ustawa, art. 18: nowelizacja z 2026 r. poprawiła tę samą frazę w bliźniaczym art. 19, a w art. 18 ją
     pominęła (D3 #14, #15).
2. **Ustawa o BOR i ustawa o SOP.**
   - 9.11.2017 Sejm dodał do ustawy o BOR art. 23a z delegacją. 8.12.2017 uchwalił ustawę o SOP, która uchyliła
     całą ustawę o BOR.
   - Art. 23a obowiązywał 5 dni. Rozporządzenie wydane na jego podstawie (Dz.U. 2018 poz. 259) obowiązywało
     3 dni, bo art. 389 ustawy o SOP utrzymuje akty z ok. 30 przepisów ustawy o BOR, ale nie z art. 23a.
   - ISAP do dziś pokazuje to rozporządzenie jako obowiązujące (D1, A1).
3. **Ustawa AML z 2018 r.**
   - Od 8 lat nie wydano rozporządzeń z art. 79 ust. 3 i art. 94. Przez to przepis przejściowy art. 181, który nie
     ma terminu, każe przesyłać zawiadomienia do GIIF „w formie pisemnej”.
   - To wbrew zasadzie elektronicznej z art. 79 ust. 1 i art. 86 ust. 1 (D5 #14).
4. **Ustawa o godle, barwach i hymnie.** Tablice i pieczęcie urzędowe od 21 lat reguluje rozporządzenie Rady
   Ministrów z 1955 r., wydane na podstawie dekretu uchylonego w 2005 r. Utrzymuje je przepis przejściowy bez
   terminu (D5 #12).
5. **CIT, art. 1 ust. 6.**
   - Delegację do określenia wzoru informacji spółek jawnych uchyliła od 1.01.2022 litera, której nie ma
     w ogłoszonym tekście Polskiego Ładu. Dopisała ją inna ustawa (Dz.U. 2021 poz. 2427), zanim Polski Ład wszedł
     w życie.
   - Ustawa nadal wymaga informacji „według ustalonego wzoru”, a rozporządzenie (Dz.U. 2021 poz. 87) ISAP
     pokazuje jako obowiązujące.
   - Czy wzór istnieje na innej podstawie, zostaje pytaniem otwartym (D1, A5).
6. **Kodeks pracy, art. 304².** Odsyła do „art. 217 § 2”, a art. 217 nie ma paragrafów od 1.01.2001 (D3 #1).
7. **Ustawa o planowaniu rodziny, art. 4a.**
   - Po utracie mocy przesłanek (1997, 2021) nie uprzątnięto przepisów towarzyszących.
   - Rozporządzenie o konsultacjach (Dz.U. 1997 poz. 104) ma w ELI status „obowiązujący” od 29 lat (D3 #19).
8. **Odesłania w przepisach o pieniądzach, które zgubiły cel.**
   - PIT art. 21 ust. 1 pkt 82a zwalnia dopłatę do świadczenia rodzicielskiego przez „ust. 3a” ustaw o ABW, SKW
     i CBA. Od 19.03.2025 tych ustępów nie ma, a dopłata dla CBA jest w ust. 5 (D3 #28).
   - Dodatek 10–50% dla pracowników KOZZD w Gostyninie odsyła do art. 37 ust. 4a ustawy o działalności leczniczej,
     który zniknął 15.07.2016 (D3 #30).

## Lista znalezisk

### D3/D2: odesłania do przepisów uchylonych lub nieistniejących (52)

Pełny opis każdego punktu, z cytatami, historią nowelizacji i ewentualnym pomostem przejściowym, jest
w `d3_findings.md`.

1. Kodeks pracy art. 304² → art. 217 § 2 (bez paragrafów od 2001).
2. PoRD art. 131 ust. 2 pkt 2: delegacja dla MON oparta na art. 130 ust. 1, uchylonym w 2013 r.
3. PoRD art. 100aa ust. 1 pkt 2 → art. 105 ust. 1 pkt 1 ustawy o kierujących pojazdami (bez punktów od 2016).
4. Specustawa ukraińska art. 1 uchylony 5.03.2026; PIT art. 52zj oraz art. 8 pkt 24 i art. 23i ustawy o ewidencji
   ludności dalej do niego odsyłają.
5. Ustawa o informatyzacji art. 13 ust. 2 pkt 2 lit. a i art. 2 ust. 2 (uchylone 6.09.2025): cytuje je 8 przepisów
   w 7 ustawach.
6. Ustawa o ewidencji ludności art. 44a ust. 7 pkt 3 lit. b (z 2026 r.) → art. 5 pkt 14 ustawy o informatyzacji,
   uchylony w 2014 r.
7. (słabszy) Ustawa o ewidencji ludności art. 23e, 23j, 23k, 23l → art. 19e ust. 2a ustawy o informatyzacji,
   uchylony 14.07.2023.
8. KPC art. 913 § 3 → art. 55 pkt 3 ustawy o KRS, uchylony 1.02.2019.
9. (słabszy) Ustawa o konglomeratach finansowych i ustawa o działalności ubezpieczeniowej → „umowa o zarządzanie”
   z art. 7 § 1 KSH, uchylonego 13.10.2022.
10. Kodeks wyborczy art. 42 § 6a i art. 103a § 2b → art. 19e ust. 1 ustawy o informatyzacji, uchylony 14.07.2023,
    przed trzema elekcjami.
11. Renta socjalna art. 10 ust. 5 (uchylony 1.01.2022) nadal w ustawie o „trzynastce” i w ustawie o świadczeniach
    opieki zdrowotnej.
12. (drobne) Ustawa dekomunizacyjna art. 3 ust. 4 → przepisy ustaw samorządowych uchylone w 2017 r.
13. Ustawa o zawodzie fizjoterapeuty art. 54 ust. 13 → art. 16 ust. 11–12, uchylone 2.09.2022.
14. Ustawa o KCPD art. 34 ust. 8: „art. 281” zamiast „art. 261” Prawa wodnego.
15. Ustawa o KCPD art. 18 ust. 2 pkt 1 lit. e: poprawiono bliźniaczy art. 19, a ten przepis pominięto.
16. (drobne) Ustawa o izbach aptekarskich art. 8 ust. 4c pkt 4 → art. 107a Prawa farmaceutycznego, uchylony
    16.04.2021.
17. Ustawa o transporcie drogowym art. 18 ust. 1 pkt 1 lit. c i d → art. 4 pkt 7a, uchylony 1.03.2011.
18. (drobne) Ustawa o żegludze śródlądowej art. 70 ust. 2: wyjątek dla ust. 3, którego uchylenie było już
    uchwalone.
19. Ustawa o planowaniu rodziny art. 4a: nieuprzątnięte przepisy po utracie mocy przesłanek.
20. (drobne) Prawo upadłościowe art. 264 ust. 1: „z zastrzeżeniem art. 296”, uchylonego 1.01.2016.
21. (drobne) Ustawa o zawodach lekarza art. 16i i 16oa → Państwowy Egzamin Modułowy, który nigdy nie wszedł
    w życie.
22. (drobne) Ustawa o źródłach ciepła art. 30 ust. 4c: „art. 4a” zamiast „ust. 4a”.
23. (historyczne, 2009–2010) Ustawa o poręczeniach i gwarancjach art. 42c ust. 5 → art. 38 ust. 3 i art. 39,
    uchylone.
24. Ustawa o izbach aptekarskich art. 8: kolejne odesłania do uchylonego rozdziału 7a Prawa farmaceutycznego.
25. Ustawa o bezpieczeństwie na obszarach wodnych art. 33 ust. 9 → PoRD art. 127 (od 2013 r. art. 129j).
26. Inspekcja Handlowa art. 3 ust. 1 pkt 1e i ustawa o recyklingu pojazdów art. 28 ust. 2a → homologacja w PoRD,
    przeniesiona w 2023 r.
27. (drobne) Specustawa jądrowa art. 9 ust. 3 pkt 3 i specustawa drogowa art. 44 → ustawa o autostradach
    art. 21–37, uchylone 18.11.2011.
28. PIT art. 21 ust. 1 pkt 82a: zwolnienie dopłaty do świadczenia rodzicielskiego odsyła do „ust. 3a” ustaw
    o ABW, SKW i CBA, przebudowanych od 19.03.2025 (DU/2024/1871). Dla CBA dopłata jest teraz w ust. 5.
29. Ustawa o PAN art. 53 ust. 5 → art. 89 ust. 1–3, 5–6 i 8. Od 1.10.2018 art. 89 ma 7 ustępów o innej treści.
30. Ustawa o działalności leczniczej art. 88 ust. 3a: dodatek 10–50% dla pracowników KOZZD odsyła do art. 37
    ust. 4a, który zniknął 15.07.2016 (DU/2016/960, „ust. 3–5 otrzymują brzmienie”).
31. Ustawa o kierujących pojazdami art. 51 ust. 4b → „ust. 3 pkt 1b” (od 3.12.2025). Poprawka DU/2026/180
    zmieniła nowelizację, która już weszła w życie, a tekst ujednolicony nadal ma błąd.
32. Ustawa o transporcie drogowym art. 39aa ust. 1b pkt 2 → „ust. 12”, skopiowane z art. 39g (od 6.08.2026).
33. Ustawa o pomocy państwa w wychowywaniu dzieci art. 23 ust. 3b: „ust. 2 pkt 2 lit. ca” zamiast art. 1 ust. 2
    pkt 2 lit. ca (od 5.03.2026).
34. KPC art. 598⁵ § 3: wyłącza art. 328 § 1¹ (wygłoszenie uzasadnienia), którego nie ma od 7.11.2019.
35. Ustawa o służbie medycyny pracy art. 10 ust. 3 pkt 2 → art. 2 ust. 2 pkt 1 lit. c, bez liter od 1.07.2011.
36. (drobne, zbiorczo) Zakresy poza ostatnią jednostkę i błędy oznaczeń: tachografy art. 37 ust. 5, Prawo
    farmaceutyczne art. 37ai ust. 1f, Prawo budowlane art. 84ab pkt 1, Prawo pocztowe art. 37 ust. 4b, PKE
    art. 347 ust. 3, wsparcie mieszkaniowe art. 22a ust. 9, potencjał obronny art. 5a pkt 3, CIT art. 15c ust. 16
    pkt 13.
37. (zbiorczo) Odesłania do Prawa działalności gospodarczej z 1999 r. W latach 2004–2018 obejmowała je ogólna
    reguła z art. 86 przepisów wprowadzających ustawę o swobodzie działalności gospodarczej. Upadła ona razem z tą
    ustawą 30.04.2018, a Prawo przedsiębiorców takiej reguły nie ma. Do PDG nadal odsyłają: UZNK art. 15 ust. 3
    („mali przedsiębiorcy”, sprzedaż poniżej marży), ustawa o rolniczych badaniach rynkowych art. 2 pkt 3 (od
    16.09.2026 kara pieniężna z art. 11a opiera się na tej definicji), ustawa o ochronie baz danych art. 5 pkt 5
    i ustawa o broni chemicznej art. 7 ust. 4 (procedura koncesyjna z art. 16–26 PDG).
38. Kodeks pracy art. 138 § 5 (ruch ciągły, od 2004): „art. 130 § 2 zdanie drugie” stosuje się odpowiednio, a to
    zdanie uchylono 30.11.2006. Wskazane przez SubQ Savant w przeglądzie D6.
39. Kodeks wyborczy art. 229: okręgowa komisja stosuje „odpowiednio” art. 69 § 3, który DU/2023/497 uchyliła
    31.03.2023 (treść przeniesiono do § 1). Ta sama ustawa zmieniała art. 229, ale odesłania nie poprawiła.
40. KSH art. 594 § 1 pkt 2 (przepis karny): „nie prowadzi księgi akcyjnej zgodnie z art. 341 § 1”. Art. 341
    uchyliła ta sama ustawa (DU/2019/1798), która nadała to brzmienie, od 1.03.2021. Naprawa uchwalona
    (DU/2026/176), w życiu od 18.02.2027.
41. Kodeks wyborczy art. 18a § 3 pkt 11: „wniosku, o którym mowa w § 19a” zamiast w art. 19a (DU/2023/497).
42. (drobne) KSH art. 630: „stosuje się w tym zakresie przepis art. 632”, uchylonego 25.09.2003.
43. Prawo energetyczne art. 52 ust. 2 pkt 3: dokumentacja urządzeń OZE „w celu skorzystania z uprawnień,
    o których mowa w art. 9e ust. 3 i art. 9o ust. 3”; art. 9o uchylony 4.05.2015, art. 9e utracił moc 1.07.2016.
44. (drobne) Ustawa o obronie Ojczyzny art. 232 ust. 1: „art. 228 ust. 1 pkt 1 i 6”, pkt 6 uchylony od 12.08.2025
    (DU/2025/1014 scaliła go z pkt 1).
45. (drobne) Ustawa o OZE art. 47 ust. 9: „ust. 8 pkt 1 oraz pkt 3”, pkt 3 uchylony od 1.10.2023 (DU/2023/1762).
46. Prawo oświatowe art. 122 ust. 8 pkt 2: dofinansowanie przy niezdanym egzaminie „w wysokości, o której mowa
    w ust. 3 pkt 1” (75 %); od 13.07.2025 (deregulacja, DU/2025/769) ust. 3 nie ma punktów.
47. Prawo bankowe art. 10 ust. 2 (od 13.09.2015): „art. 9d ust. 2”, uchylony 1.11.2015 przez równoległą ustawę
    o nadzorze makroostrożnościowym (DU/2015/1513).
48. (drobne) Ustawa o świadczeniach z NFZ art. 106 ust. 10 pkt 5: „art. 20 i art. 21”, art. 21 uchylony 1.09.2020.
49. Prawo o ruchu drogowym art. 131 ust. 2 pkt 2: upoważnienie do rozporządzenia o współdziałaniu ŻW z Policją
    „w sprawach, o których mowa w art. 130 ust. 1”; art. 130 uchylony 19.01.2013.
50. Prawo farmaceutyczne art. 78 ust. 1 pkt 8: hurtownia przechowuje „dokumenty, o których mowa w pkt 6”;
    pkt 6 uchylony od 1.01.2017.
51. Prawo farmaceutyczne art. 116 ust. 2: laboratoria wykonują „zadania, określone w art. 65 ust. 8”;
    art. 65 ust. 8 uchylony 1.05.2007.
52. Ustawa o bankach spółdzielczych art. 22i ust. 4: to samo odesłanie do art. 9d ust. 2 Prawa bankowego co #47;
    tekst jednolity ma przy nim odnośnik o uchyleniu z 2015 r.

### D5: upoważnienia bez obowiązującego rozporządzenia (20)

Szczegóły w `d5_findings.md`.

1. Ustawa o Państwowym Ratownictwie Medycznym art. 45a: od 30.05.2025 brak rozporządzenia o maksymalnym czasie
   przyjęcia pacjenta od zespołu ratownictwa.
2. Ustawa o elektromobilności art. 41 ust. 6: rozporządzenie wygasło 25.12.2024, nowego brak.
3. (słabsze) Prawo bankowe art. 105a ust. 7: od 2015 r. brak rozporządzenia.
4. Prawo lotnicze art. 128b: rozporządzenie wygasło 2.10.2020; artykuł wykonuje uchylone rozporządzenie
   UE 1034/2011.
5. Ustawa o wspieraniu rozwoju usług i sieci telekomunikacyjnych art. 16a ust. 9: od 23.10.2023 brak
   rozporządzenia o Funduszu Szerokopasmowym.
6. (słabsze) Ustawa o przeciwdziałaniu narkomanii art. 38 ust. 5: od 1.03.2017 brak rozporządzenia.
7. Ustawa o uruchamianiu środków z budżetu UE na WPR art. 9a ust. 5: rozporządzenie wygasło 2.09.2019.
8. (słabsze) Ustawa o zaopatrzeniu inwalidów wojennych art. 23b ust. 6: od 1.01.2016 brak rozporządzenia.
9. (słabsze) PoRD art. 129h ust. 5: od 1.01.2016 brak rozporządzenia o fotoradarach.
10. Ustawa o szczególnej opiece geriatrycznej art. 24 ust. 4: od 1.01.2024 brak rozporządzenia.
11. Ustawa o publicznej służbie krwi art. 17 ust. 17 i 19: od 2016 r. brak rozporządzeń o systemie e-krew.
12. Ustawa o godle art. 3 ust. 4 i art. 16d: od 2005 r. stosowane jest rozporządzenie z 1955 r.
13. Ustawa o świadczeniach opieki zdrowotnej art. 31j: rozporządzenie utraciło moc 23.01.2019, ISAP pokazuje je
    jako obowiązujące.
14. Ustawa AML art. 79 ust. 3 i art. 94: zawiadomienia do GIIF „w formie pisemnej”.
15. Ustawa o zagospodarowaniu wspólnot gruntowych art. 15 ust. 2: od 30.03.2001 brak rozporządzenia o wzorze
    statutu spółki. ISAP pokazuje jako obowiązujące zarządzenie ministrów z 1964 r. (M.P. poz. 145). Ustawa z 2000 r.
    ma dwie sprzeczne reguły: art. 75 ust. 2 (utrata mocy) i art. 78 (utrzymanie do zastąpienia).
16. Prawo lotnicze art. 65a ust. 2: od 18.09.2011 brak rozporządzenia o wsparciu inwestycji lotniskowych.
17. (słabsze) Prawo wodne art. 251e ust. 2: od 1.07.2024 brak rozporządzenia o broni i środkach przymusu
    Inspekcji Wodnej.
18. Prawo o ruchu drogowym art. 129g ust. 5: od 31.12.2010 brak rozporządzenia o wzorach dokumentów GITD
    w postępowaniu wykroczeniowym z fotoradarów. Sama procedura działa od 1.07.2011.
19. (słabsze) Ustawa o przeciwdziałaniu narkomanii art. 43 ust. 2: od 2005 r. sprawozdania do GIF opiera się
    wyłącznie na rozporządzeniu z 2003 r. do ustawy uchylonej (art. 89, bez terminu). Rozporządzenie posługuje się
    starymi pojęciami i nie obejmuje podmiotów dodanych później.
20. (słabsze) Prawo przewozowe art. 41 ust. 3 i 4: od 17.12.2016 brak rozporządzeń o właściwościach opakowania,
    choć ust. 2 każe je stosować, gdy przepisów o normalizacji brak.

### D6: wady widoczne z tekstu ustawy (34)

Cały tekst ujednolicony kodeksu w jednym zapytaniu do SubQ Savant 1.4 (okno 4M), każde wskazanie przeczytane
i sprawdzone w historii nowelizacji. Szczegóły i odrzucone wskazania w `d6_findings.md`.

1. KPA art. 189k § 4 (od 1.06.2017): ulgi w karach administracyjnych przy pomocy publicznej na klęski i zaburzenia
   w gospodarce odsyłają do „§ 3 pkt 2” (pomoc de minimis) zamiast do listy ulg w § 1. Zdanie przepisano z art. 64
   ust. 3 ustawy o finansach publicznych bez przenumerowania.
2. KC art. 860 § 4 (wejdzie w życie 1.11.2028, DU/2026/507): „Czynności, o których mowa w § 1” (definicja umowy
   spółki) zamiast § 3 (wzory w CEIDG). Skopiowane z art. 7¹ § 2 KSH.
3. KPK art. 338 § 5: od 1.10.2029 „operator pocztowy, o którym mowa w art. 131 § 1 pkt 1”, choć nowe brzmienie
   art. 131 (e-doręczenia, uchwalone w 2020 r.) ma tam adres do doręczeń elektronicznych. Ta sama ustawa poprawiła
   bliźniaczy art. 132 § 1a; art. 338 § 4–5 i 334 § 2a dodano w 2021 r. pod stare brzmienie.
4. KK art. 43 § 1a: ramy 3–12 miesięcy dla obowiązku zgłaszania się obejmują art. 41a § 1 i § 2, ale nie § 1a
   dodany 1.10.2023 (DU/2022/2600, która zmieniała sąsiednie artykuły).
5. (drobne) KPK art. 232b § 3: „o którym mowa w ust. 2” w kodeksie z paragrafami (od 2020).
6. (drobne) KPC art. 959–960: „dwóch/trzech artykułów poprzedzających” obejmuje uchylony art. 957.
7. KPSW art. 76 § 1: „notatki urzędowe, o których mowa w art. 37 § 2”. Od 9.11.2014 (DU/2014/579) § 2 mówi
   o protokołach rozprawy, a notatka urzędowa przeszła do § 12.
8. KKS art. 51 § 4: przedawnienie wykonania „środka zabezpieczającego określonego w art. 47 § 3”. Ta sama ustawa
   (DU/2005/1479, od 17.12.2005) przeniosła środek zabezpieczający do § 4, a w § 3 umieściła środek karny.
9. Kodeks wyborczy art. 195 § 2 pkt 1 (skrócenie terminów przy skróceniu kadencji Sejmu): lit. b skraca termin
   z art. 170 § 3, w którym od DU/2023/497 nie ma terminu (ta sama ustawa przepisała lit. b). Lit. d skraca
   termin z art. 210 § 3, który zniknął 26.08.2014.
10. (drobne) Kodeks wyborczy art. 53c § 2: zgłoszenie „po terminie z art. 53b § 1” pozostawia się bez
    rozpoznania, bez wyjątku dla zgłoszeń dopuszczonych po tym terminie przez § 1a (od 31.03.2023).
11. Ustawa o VAT art. 15a ust. 13: do nowej umowy o przedłużenie grupy VAT stosuje się „ust. 7” (zakaz
    członkostwa w dwóch grupach) zamiast ust. 10 (treść umowy). Błąd od uchwalenia (DU/2021/2105), naprawa
    uchwalona (DU/2026/1270), w życiu od 1.01.2027.
12. Prawo energetyczne art. 11zn ust. 13: wykreślenie obywatelskiej społeczności energetycznej z urzędu
    „z przyczyn, o których mowa w ust. 11 pkt 2 i 3” (przyczyny odmowy wpisu) zamiast ust. 12 pkt 2 i 3
    (przyczyny wykreślenia). Bliźniaczy art. 5b4 ust. 8 (agregatorzy) odsyła poprawnie. Błąd od DU/2023/1681.
13. (drobne) Prawo energetyczne art. 7 ust. 8e1 pkt 3: dwa razy „art. 8d11 pkt 3” zamiast ust. 8d11 (DU/2022/2687).
14. Ustawa o OZE art. 160n ust. 10 (od 27.11.2025, DU/2025/1535): tryb „ustawy z dnia 8 października 2008 r.
    o udostępnianiu informacji o środowisku”, a ustawa jest z 3 października 2008 r.; ta sama nowelizacja
    pięć razy podaje datę poprawnie.
15. Ustawa o OZE art. 2 pkt 40: „zboża pełnowartościowe” według „art. 7 rozporządzenia wymienionego w pkt 3”,
    a pkt 3 (biomasa) od 14.07.2018 (DU/2018/1276) nie wymienia żadnego rozporządzenia. Definicja działa
    w warunkach aukcji (art. 73 ust. 2 pkt 1).
16. Ustawa o obronie Ojczyzny art. 472 ust. 11: fundusz na zapomogi dla byłych żołnierzy „o którym mowa
    w ust. 8”, a tworzy go ust. 7 (ust. 8 dotyczy środków dla czynnych żołnierzy). Błąd od uchwalenia.
17. (drobne) Ustawa o OZE art. 4 ust. 2 pkt 3 lit. b: „prosumenta wirtualnego energii elektrycznej” zamiast
    zdefiniowanego „prosumenta wirtualnego energii odnawialnej”.
18. Prawo lotnicze art. 205b ust. 6 pkt 2 i art. 96 ust. 5a (od 1.04.2019, DU/2019/235): „rozporządzenia nr
    261/2006/WE” zamiast 261/2004/WE (prawa pasażerów) i „1178/2001/UE” zamiast 1178/2011/UE (licencje).
19. (drobne) Prawo lotnicze art. 205a: „Rzecznik Praw Pasażerów” i „Rzecznik Praw Pasażera” w jednym artykule.
20. Prawo lotnicze art. 171c: zgłaszanie zmian „danych, o których mowa w art. 166 ust. 2”; od 1.04.2019 ust. 2
    mówi tylko o wzorze wniosku z rozporządzenia, katalog danych zniknął.
21. Prawo ochrony środowiska art. 315 ust. 3: porę dnia i nocy przy karach za hałas wyznacza „art. 112a pkt 2”,
    który od 14.11.2019 (DU/2019/2087) definiuje główną drogę; przedziały czasu są w pkt 1 lit. b.
22. Prawo oświatowe art. 101 ust. 3: wicedyrektor przedszkola „w innych przypadkach niż określone w ust. 1”,
    a przypadki są w ust. 2 (od uchwalenia).
23. (drobne) POŚ art. 421l: „Ekologiczny Fundusz Poręczeń i Gwarancji” i „…Gwarancji i Poręczeń”.
24. PSWiN art. 45 ust. 4 pkt 4: przy likwidacji uczelni niepublicznej „art. 36 ust. 11” (kontynuacja kształcenia)
    zamiast ust. 12 (kto kończy wszczęte postępowania o stopnie). Od uchwalenia (2018).
25. Ustawa o Policji art. 25 ust. 21b (od 19.05.2028, ustawa o zawodzie psychologa DU/2026/187): „art. 13c pkt 3”
    zamiast ust. 13c pkt 3; błąd w przepisie, który jeszcze nie obowiązuje.
26. (drobne) Ustawa o obrocie instrumentami finansowymi art. 110ed ust. 2: „rozporządzenia 575/213” (CRR to 575/2013).
27. (drobne) Ustawa o rynku pracy art. 55 ust. 7 pkt 1: „dokumentów, o których mowa w ust. 1” zamiast ust. 5.
28. (drobne) PoRD art. 86 ust. 1: wyłączenie z „zezwolenia starosty, o którym mowa w art. 83 ust. 1 pkt 1 lit. b”;
    od 22.09.2009 lit. b nie zna zezwolenia, a ustawodawca przepisał to wyłączenie jeszcze trzy razy (2009, 2012, 2016).
29. (drobne) Ustawa o świadczeniach art. 97 ust. 3 pkt 10: „kwoty, o których mowa […] w art. 102 ust. 5 pkt 29”;
    pkt 29 od uchwalenia (2012) dotyczy informacji o umowach i nie zawiera kwot.
30. Prawo farmaceutyczne art. 106 ust. 1: zezwolenie na aptekę szpitalną wymaga kierownika spełniającego art. 88
    ust. 2, a od 16.04.2021 (ustawa o zawodzie farmaceuty) to wymogi dla apteki ogólnodostępnej; kierownika apteki
    szpitalnej określa odtąd art. 93 ust. 3, który celowo wyłącza art. 88 ust. 2.
31. Ustawa o OZE, załącznik część I.2 (od 1.04.2025): odsyła do metodyki w części II.3 i wartości w II.4–II.5;
    w tym załączniku metodyka to II.2, a II.5 nie istnieje. Tekst skopiowany z załącznika do ustawy o biokomponentach
    (ta sama ustawa DU/2025/303), gdzie numeracja jest inna.
32. (drobne) Prawo energetyczne art. 5ac ust. 6 pkt 5: umowy sprzedaży rezerwowej „o których mowa w ust. 2” zamiast
    ust. 3 (od 7.09.2023).
33. (drobne) Prawo energetyczne art. 45a ust. 1: ceny dynamiczne „publikowane przez podmiot, o którym mowa w art. 5
    ust. 4f” zamiast ust. 4i (giełda; od 7.09.2023).
34. (drobne) Prawo farmaceutyczne art. 3 ust. 3: „Prezes Urzędu Produktów Leczniczych…” bez „Rejestracji”; nazwę
    wpisała w 2011 r. ta sama ustawa, która utworzyła Urząd Rejestracji i gdzie indziej używa pełnej nazwy.

Poza liczbą: urzędowy tekst jednolity Prawa farmaceutycznego (od DU/2016/2142 do DU/2026/612) w art. 31 ust. 1a
zachowuje „decyzji ministra właściwego do spraw zdrowia”, choć DU/2011/451 zastąpiła te wyrazy w każdym przypadku
wyrazami „Prezes Urzędu”.

### D4: metadane ELI (39 + 2)

Szczegóły w `d4_findings.md`.

- 39 aktów z błędną datą wejścia w życie w ISAP: 24 różnią się od przepisu aktu o rok albo miesiąc, 15 kolejnych
  ma datę wcześniejszą, niż pozwala dzień ogłoszenia (np. DU/2024/1618: 8.02 zamiast 8.11.2024). Przykłady: DU/2025/965
  („z dniem 14 czerwca 2026 r.”, ISAP 14.06.2025), DU/2025/1600 (4.12.2026, ISAP 4.12.2025), DU/2025/793 (MON,
  3.07.2025, ISAP 3.07.2026), DU/2019/1908 (1.08.2020, ISAP 1.08.2019, przed ogłoszeniem), DU/2025/1522
  (6.02.2026, ISAP 6.02.2025, przed podpisaniem).
- DU/2001/624 (ramowe statuty szkół) straciło moc najpóźniej 1.09.2019 (art. 5 DU/2013/1265 w brzmieniu
  DU/2016/35), ISAP: „obowiązujący”.
- DU/2020/698 (wzory dokumentów stanu cywilnego) straciło moc z wejściem w życie następcy (DU/2023/1023,
  wg ELI 15.02.2024), ISAP: „obowiązujący”.

### D1: rozporządzenia bez podstawy, pokazywane jako obowiązujące (22)

Uruchomiliśmy D1 na 10 916 obowiązujących rozporządzeniach i uwzględniliśmy ponad 700 automatycznie znalezionych
zdań przejściowych. Zostało 669 rozporządzeń, których każda podstawa jest martwa.

Ręcznie przeczytaliśmy 64 z nich: normatywne, od 2005 r., po odsianiu aktów jednorazowych i zmieniających. Bilans:

- 22 „zombie”: brak podstawy i brak przepisu utrzymującego, a ISAP podaje status „obowiązujący”;
- 24 utrzymane przepisem przejściowym, którego automat nie znalazł;
- 17 jednorazowych lub wykonanych;
- 1 artefakt parsera (zapis ISAP „art. 147 m” zamiast „art. 147m”).

Po wprowadzeniu wyników do generatora Lean liczba ta spadła do 643. Nieprzeczytane, według podziału po tytułach:
ok. 220 jednorazowych, ok. 140 zmieniających, 41 z błędną podstawą w ISAP (M1) i ok. 190 normatywnych sprzed
2005 r. Pełna lista z aktami uchylającymi i datami jest w `d1_triage.md`, m.in.:

- wzór zgłoszenia wierzytelności (art. 239 Prawa upadłościowego uchylony z dniem 1.12.2021);
- kody ECRIS (art. 12a ustawy o KRK, 14.04.2026);
- wynagrodzenia egzaminatorów WORD (do 30.06.2023);
- trzy rozporządzenia wyborcze zastąpione na podstawie Kodeksu wyborczego (2011, 2015);
- rozporządzenia o Biurze Nadzoru Wewnętrznego (podstawy uchylone 31.10.2026).

### M1: błędy metadanych ISAP (50)

Pole „Podstawa prawna z art.” w ISAP wskazuje inny przepis niż preambuła rozporządzenia. Przykłady typów:

- rozporządzenie jako podstawa samego siebie;
- ustawa zmieniająca zamiast zmienianej;
- „poz. 1083” zamiast „1983”;
- „art. 36b” zamiast „30b”.

Lista jest w `m1_isap_metadata.md`. Te pomyłki wpływają na każde narzędzie, które ufa metadanym. D5 musi być
krzyżowany z preambułami.

## Co sprawdza Lean

- `lean/PlLaw/D1/` (36 modułów, 10 575 rozporządzeń): `faults_eq` i `partials_eq`. Lista rozporządzeń bez żywej
  podstawy na dzień migawki jest twierdzeniem sprawdzanym przez jądro, a pomosty przejściowe mają daty końcowe.
- `lean/PlLaw/D3/Findings.lean`: odesłania wiszące, słabe (z pomostem), „martwe od urodzenia”, pomyłki numeru
  i pominięte bliźniaki, każde z historią od 2000 r.
- `lean/PlLaw/D5/Findings.lean`: luki, prowizoria, zombie ISAP i dzień początku każdej luki.

`lake build` przechodzi. Lean nie sprawdza, czy dane są zgodne z rzeczywistością; to robi weryfikacja ręczna.
Sprawdza za to spójność wniosków z danymi i z regułami czasu.

## Zastrzeżenia

- Wszystkie znaleziska są przeczytane, ale nie przeszły recenzji prawnika. „Słabsze” oznacza istnienie
  argumentu, że przepis działa (np. pomost przejściowy dla starych certyfikatów).
- Statusy ISAP sprawdzaliśmy 10.12.2026. ISAP może zaktualizować status świeżych przypadków (np. BNW,
  31.10.2026).

## Odtwarzanie

`docs/REPRODUCE.md`. Klucze API są potrzebne tylko do triage (Jev, opcjonalnie). Detektory i Lean działają bez
nich.
