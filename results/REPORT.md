# Raport: martwe odesłania, martwe delegacje i nieaktualne statusy w polskim prawie

Stan na 10.12.2026. Repozytorium prywatne. O publikacji decyduje właściciel.

## W skrócie

Sprawdziliśmy maszynowo obowiązujące ustawy i rozporządzenia z Dziennika Ustaw (teksty z ISAP i API ELI Sejmu)
pod kątem kilku rodzajów usterek. Każdą flagę przeczytał Claude (Claude Code), zanim trafiła do raportu; żadnej nie sprawdził prawnik. Większość flag
okazuje się artefaktem parsera albo przypadkiem uratowanym przez przepis przejściowy. Wynik:

| klasa | co to jest | potwierdzone | szczegóły |
|---|---|---|---|
| D3/D2 | przepis ustawy odsyła do przepisu uchylonego albo nieistniejącego | **51** (w tym 2 słabsze, 12 drobnych, 1 historyczne; #36 i #37 zbiorcze; #49 okazał się duplikatem #2; daty uchylenia sprawdzone audytem 12.12.2026) | `d3_findings.md` |
| D5 | ustawa każe wydać rozporządzenie, a obowiązującego nie ma | **21** (w tym 7 słabszych) | `d5_findings.md` |
| D1 | rozporządzenie straciło podstawę ustawową, a ISAP pokazuje je jako obowiązujące | **22** (w tym 1 przypadek koordynacji ustaw) | `d1_triage.md` |
| D6 | wada widoczna z samego tekstu kodeksu (odesłanie do jednostki o innej treści, luka, brak koordynacji nowelizacji) | **153** (w tym 105 drobnych; #132 osłabione audytem 13.12; fale 1–4: 36 kodeksów i ustaw, fala 5: 1133 ustawy; czytał SubQ Savant) | `d6_findings.md` |
| M1 | metadane ISAP („Podstawa prawna z art.”) niezgodne z preambułą rozporządzenia | **50** (od 2000 r.) | `m1_isap_metadata.md` |
| D8 | obowiązująca ustawa odsyła do aktu UE, który już nie obowiązuje (sprawdzone w EUR-Lex/CELLAR) | **30** (numery do #31; w 15 na odesłaniu stoi sankcja) | `d8_findings.md` |
| D4 | metadane ELI: data wejścia w życie niezgodna z tekstem aktu; status „obowiązujący” mimo relacji „uznany za uchylony” | **39** dat + **2** statusy (oraz 66 sprzeczności redakcyjnych) | `d4_findings.md` |
| D9 | wada ustawy opisana przez sąd w uzasadnieniu (SAOS; NSA/WSA, KIO i sądy powszechne z JuDDGES), a przepis do dziś ma to samo brzmienie | **27** (w tym 15 drobnych) oraz potwierdzenie D8 #5 wyrokiem | `d9_findings.md` |

Każde znalezisko z D3, D5 i D1 jest też zapisane w Lean 4 (to nie jest formalizacja reguł prawa, tylko
twierdzenia o datach wyciągniętych ze źródeł; Lean nie sprawdza, czy dane przepisaliśmy poprawnie). Jądro Lean sprawdza (`decide`) na danych z ELI, że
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
   - Przepis wyłącza „art. 281 ust. 1” Prawa wodnego, a powinien art. 261 ust. 1. Pięć bliźniaczych specustaw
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

### D3/D2: odesłania do przepisów uchylonych lub nieistniejących (51)

Pełny opis każdego punktu, z cytatami, historią nowelizacji i ewentualnym pomostem przejściowym, jest
w `d3_findings.md`.

1. Kodeks pracy art. 304² → art. 217 § 2 (bez paragrafów od 2001).
2. PoRD art. 131 ust. 2 pkt 2: delegacja dla MON oparta na art. 130 ust. 1, uchylonym 4.06.2018 (wcześniej błędnie: 2013; korekta 12.12.2026).
3. PoRD art. 100aa ust. 1 pkt 2 → art. 105 ust. 1 pkt 1 ustawy o kierujących pojazdami (bez punktów od 4.06.2018, tego samego dnia, w którym zaczął obowiązywać art. 100aa; wcześniej błędnie: 2016; korekta 12.12.2026).
4. Specustawa ukraińska art. 1 uchylony 5.03.2026; PIT art. 52zj oraz art. 8 pkt 24 i art. 23i ustawy o ewidencji
   ludności dalej do niego odsyłają.
5. Ustawa o informatyzacji art. 13 ust. 2 pkt 2 lit. a i art. 2 ust. 2 (uchylone 6.09.2025): cytuje je 9 przepisów
   w 8 ustawach.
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
49. (duplikat #2, liczony raz) Prawo o ruchu drogowym art. 131 ust. 2 pkt 2: upoważnienie do rozporządzenia
    o współdziałaniu ŻW z Policją „w sprawach, o których mowa w art. 130 ust. 1”; art. 130 uchylony 4.06.2018.
50. Prawo farmaceutyczne art. 78 ust. 1 pkt 8: hurtownia przechowuje „dokumenty, o których mowa w pkt 6”;
    pkt 6 uchylony od 1.01.2017.
51. Prawo farmaceutyczne art. 116 ust. 2: laboratoria wykonują „zadania, określone w art. 65 ust. 8”;
    art. 65 ust. 8 uchylony 1.05.2007.
52. Ustawa o bankach spółdzielczych art. 22i ust. 4: to samo odesłanie do art. 9d ust. 2 Prawa bankowego co #47;
    tekst jednolity ma przy nim odnośnik o uchyleniu z 2015 r.

### D5: upoważnienia bez obowiązującego rozporządzenia (21)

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
13. Ustawa o świadczeniach opieki zdrowotnej art. 31j: rozporządzenie obowiązywało do 23.01.2019, ISAP pokazuje je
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
21. Ustawa o Polskiej Agencji Kosmicznej art. 3a ust. 6: od 20.07.2019 brak rozporządzenia o warunkach i trybie
    udzielania wsparcia przez Agencję (znalezione 11.12.2026 przy porównaniu modeli Snap i Jev).

### D6: wady widoczne z tekstu ustawy (153)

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

Pozycje 35–153 (fala 5, 11–12.12.2026: SubQ Savant przeczytał 1133 ustawy w 101 paczkach, 636 wskazań);
kolejność czytania wskazań o niższej pewności ustalał SubQ Snap 1.3 (docs/research/snap_vs_jev.md). Każde
potwierdzone wskazanie przeczytane w tekście, część sprawdzona w historii nowelizacji; uzasadnienia w `d6_findings.md`.

35. Ustawa o Państwowej Inspekcji Sanitarnej art. 37aa ust. 2 pkt 9: w ewidencji laboratoriów badania biegłości
    „zrealizowane niepóźniej niż w terminie 2 lat od dnia wystąpienia ze zgłoszeniem”, w zgłoszeniu (ust. 3 pkt 9)
    te same badania „niewcześniej niż w terminie 2 lat przed dniem wystąpienia z tym zgłoszeniem”
36. Ustawa o PIS art. 37ab ust. 2: w BIP publikuje się „datę przyjęcia zgłoszenia, o którym mowa w ust. 1 pkt 4”, a
    art. 37ab ust. 1 pkt 4 to „państwowi graniczni inspektorzy sanitarni” (administratorzy danych); zgłoszenie
    laboratorium reguluje art. 37aa ust. 1 pkt 4
37. (drobne) Ustawa o rybactwie śródlądowym art. 6e ust. 1: kwalifikacje następcy prawnego „określone w przepisach
    wydanych na podstawie art. 6d ust. 27”, a upoważnienie do rozporządzenia jest w ust. 26; ust. 27 to wytyczne do
    tego rozporządzenia
38. Ustawa o ochronie granicy państwowej art. 16b ust. 12 pkt 2: do wniosku o rekompensatę dołącza się „dokumenty
    potwierdzające pozostawanie ubezpieczonych, o których mowa w ust. 6 pkt 1, w ubezpieczeniach emerytalnym i
    rentowych”, a ust. 6 pkt 1 to rekompensata w wysokości 65 % przychodu; ubezpieczonych wymienia ust. 6 pkt 2 …
39. Ustawa o grobach i cmentarzach wojennych art. 6 ust. 4l: wzór umowy o dotację „na dofinansowanie zadań
    wykonanych w okresie 3 lat poprzedzających rok złożenia wniosku”, a ust. 4m dopuszcza dotację tylko na zadania,
    „które zostaną wykonane w roku złożenia wniosku […] lub w roku następującym”
40. (drobne) Ustawa o cmentarzach i chowaniu zmarłych art. 7 ust. 6: „przepis art. 6 ust. 4 ma zastosowanie również
    do zwłok pochowanych w tym dwudziestoletnim okresie”, a o przenoszeniu szczątków przy zmianie przeznaczenia
    terenu mówi dziś art. 6 ust. 7
41. (drobne) Ustawa o Straży Granicznej art. 11ab ust. 13 i 14: przepis o przeglądaniu bagaży i sprawdzaniu
    ładunków mówi o „bezzasadności […] dokonania kontroli osobistej” i o zażaleniu składanym „według miejsca
    dokonania kontroli osobistej”
42. (drobne) Ustawa o zawodzie felczera art. 2c ust. 2: komisję w sprawie niezdolności felczera powołuje Naczelna
    Rada Lekarska (ust. 1), a „o powołaniu komisji minister właściwy do spraw zdrowia powiadamia” felczera
43. (drobne) Ustawa o znakach Sił Zbrojnych, załączniki nr 4a i 5a: według art. 14 ust. 2 i 3 wzór strony głównej
    sztandaru zawierają załączniki 4 i 4a, a strony odwrotnej 5 i 5a; tymczasem załącznik 4a ma podpis „strona
    odwrotna”, a 5a „strona główna”
44. Ustawa o ochronie zdrowia psychicznego art. 18 ust. 6 pkt 3 i ust. 7: dla tej samej sytuacji z ust. 5 (o
    przymusie decyduje kierujący akcją medycznych czynności ratunkowych) ust. 6 pkt 3 dopuszcza „przytrzymanie,
    przymusowe podanie leków lub unieruchomienie”, a ust. 7 – tylko „przytrzymanie lub unieruchomienie”
45. (drobne) Ustawa o zakazie stosowania wyrobów zawierających azbest art. 7a ust. 6: uprawnienia przysługują
    „również pracownikom zatrudnionym w zakładach, które, zgodnie z art. 1 ust. 3, produkują wyroby zawierające
    azbest”, a od 1.06.2009 art. 1 ust. 3 nie dopuszcza żadnej produkcji
46. (drobne) Ustawa o wykonywaniu mandatu posła i senatora art. 8 ust. 1: „W zawiadomieniu, o którym mowa w art. 7c
    ust. 1, Marszałek […] wyznacza termin”, a zawiadomienie posła o treści wniosku jest dziś w art. 7c ust. 1b
47. (drobne) Ustawa o zaopatrzeniu emerytalnym żołnierzy zawodowych art. 31 ust. 5: odwołanie do sądu „w przypadku
    niewydania […] decyzji w terminie określonym w ust. 3”, a ust. 3 nie określa terminu; 60 dni jest w ust. 3a
48. (drobne) Ustawa o listach zastawnych i bankach hipotecznych art. 30 ust. 1 pkt 2: powiernik sprawdza wartość
    „zgodnie z regulaminem, o którym mowa w art. 22 ust. 2”, a regulamin określa art. 22 ust. 5 (ust. 2 to
    ekspertyza)
49. Ustawa o zapobieganiu zanieczyszczaniu morza przez statki art. 36a pkt 11 i art. 37 pkt 23: kara do 50 000 SDR
    za to, że kapitan „nie informuje portu […] o odpadach ze statków […] zgodnie z art. 10 ust. 7”, i kara za to,
    że „nie zdaje odpadów ze statków do portowych urządzeń […] zgodnie z art. 10 ust. 6”; tymczasem obowiązek …
50. (drobne) Ustawa o rehabilitacji zawodowej i społecznej art. 6c ust. 3g: „ustalenie poziomu potrzeby wsparcia, o
    którym mowa w art. 4b ust. 2”, a poziom potrzeby wsparcia określa art. 4b ust. 3; ust. 2 wymienia tylko osoby,
    którym potrzebę się ustala
51. Ustawa o organizacji rynków owoców i warzyw oraz rynku chmielu art. 40 ust. 4 pkt 1 lit. b: grzywna dla tego,
    kto „wbrew obowiązkowi określonemu w art. 13 ust. 1 […] pkt 4 – nie przekazuje informacji o szacunkowych
    kwotach wkładu Unii Europejskiej […] do funduszu operacyjnego”, a od 3.10.2015 te informacje wymienia art. 13 …
52. (drobne) Ustawa o zapasach ropy naftowej art. 21b ust. 7: oświadczenie dla producenta gazu płynnego (LPG)
    przekazuje się „w przypadku, o którym mowa w ust. 3”, a ust. 3 dotyczy paliw „z wyłączeniem gazu płynnego
    (LPG)”; przypadek LPG opisuje ust. 6
53. (drobne) Ustawa o bezpieczeństwie żywności i żywienia art. 42 ust. 4 i 5: atesty na grzyby świeże i suszone
    „według wzoru określonego na podstawie art. 44 pkt 3”, a art. 44 pkt 3 to wykaz przetworów grzybowych; wzory
    atestów to art. 44 pkt 5
54. (drobne) Ustawa o zbiorowym zaopatrzeniu w wodę art. 4i ust. 6: ocenę ryzyka przechowuje się 12 lat, „a w
    przypadku, o którym mowa w ust. 6, przez okres dłuższy” – ust. 6 odsyła do samego siebie
55. (drobne) Ustawa o zasadach prowadzenia polityki rozwoju art. 14lg pkt 5: audyt „zgodnie z wymogami wynikającymi
    z rozporządzenia 2021/214”; w całej ustawie 37 razy „2021/241” (Instrument na rzecz Odbudowy i Zwiększania
    Odporności), „2021/214” tylko tutaj
56. Ustawa o SKW oraz SWW art. 10 ust. 1b i 1d: żołnierzom w zespołach zadaniowych SWW (ust. 1b) i SKW (ust. 1d)
    „przysługują uprawnienia, o których mowa w art. 26, art. 28 i art. 30”; tymczasem art. 26 to czynności
    funkcjonariuszy SWW (dla SKW – art. 25), a art. 30 to użycie środków przymusu i broni przez funkcjonariuszy SKW
    …
57. (drobne) Ustawa o giełdach towarowych art. 2: dwa punkty 21 i dwa punkty 22; pkt 22 i 23 definiują manipulację
    i próbę manipulacji przez „rozporządzenie wymienione w pkt 21”, a pierwszy pkt 21 to rozporządzenie 1031/2010
    (aukcje uprawnień), drugi – rozporządzenie 1227/2011 (REMIT)
58. (drobne) Ustawa o sporcie: dwa różne art. 38a – „powszechne korzystanie ze środowiska” (boiska, korty,
    pumptracki) i ochrona prawna sędziego sportowego
59. (drobne) Ustawa o Karcie Dużej Rodziny art. 36 ust. 1: limit wydatków na lata 2017–2028 „wynosi 1 541,55 mln
    zł”, a suma limitów rocznych w pkt 1–12 daje 1 542,55 mln zł
60. Ustawa o biegłych rewidentach art. 162 ust. 2 pkt 2 i art. 159 ust. 5a: łączna kara pieniężna „nie może
    przekraczać […] kwoty 250 000 zł ani nie może być niższa od najwyższej z orzeczonych kar pieniężnych”, a od
    1.01.2019 pojedyncza kara z art. 159 ust. 5a może wynosić do 500 000 zł
61. (drobne) Specustawa jądrowa (DU/2011/789) art. 35a ust. 5: karę uiszcza się „w terminie 14 dni od dnia
    doręczenia postanowienia, o którym mowa w ust. 2”, a ust. 2 dotyczy skarg do sądu administracyjnego;
    postanowienie wymierzające karę jest w ust. 4
62. (drobne) Ustawa o przeciwdziałaniu zagrożeniom przestępczością na tle seksualnym art. 22e ust. 7: minister może
    powołać do grupy „ekspertów z dziedziny wskazanej w ust. 2 lub innej dziedziny”, a ust. 2 mówi tylko, że
    członków Zespołu powołuje minister; dziedziny stałych ekspertów wymienia ust. 4
63. (drobne) Ustawa o nieodpłatnej pomocy prawnej art. 11c: program kursu doszkalającego uwzględnia „ostatnie
    zamieszczone wnioski, o których mowa w art. 12 ust. 2”, a od 16.05.2020 art. 12 ust. 2 to upoważnienie
    wicestarosty do przekazania informacji; wnioski z analizy są w art. 12 ust. 5
64. (drobne) Ustawa o drodze wodnej łączącej Zalew Wiślany z Zatoką Gdańską (DU/2017/820) art. 24 ust. 3: jeżeli
    „nie dojdzie do zawarcia porozumienia, o którym mowa w ust. 1”, warunki zajęcia terenu ustala wojewoda; ust. 1
    daje prawo nieodpłatnego zajęcia terenu, porozumienie przewiduje ust. 2
65. (drobne) Ustawa o wspieraniu rozwoju sektora rybackiego z udziałem EFR (DU/2009/619) art. 27 ust. 2 pkt 2:
    pomoc wypłacona w wysokości wyższej niż określona „w umowie o dofinansowanie lub w decyzji, o której mowa w
    art. 9 pkt 4 lit. b”, a decyzja to art. 9 pkt 4 lit. a, lit. b to umowa
66. (drobne) Ustawa o kredycie konsumenckim art. 59d ust. 1b: „W zawiadomieniu, o którym mowa w ust. 2”, podmiot z
    innego państwa EOG wskazuje swoje organy nadzorcze; zawiadomienie KNF przewiduje ust. 1a, a ust. 2 dotyczy
    przeliczania minimalnego kapitału zakładowego
67. (drobne) Ustawa o działalności ubezpieczeniowej i reasekuracyjnej art. 145 ust. 2: w artykule o powództwie o
    stwierdzenie nieważności uchwały walnego zgromadzenia TUW legitymację określa zdanie „Prawo do wytoczenia
    powództwa o uchylenie uchwały […] przysługuje osobom, o których mowa w art. 144 ust. 2”
68. (drobne) Ustawa o rybołówstwie morskim art. 54 ust. 5: zmiany kwot uwzględnia się w zezwoleniach „armatorów
    zrzeszonych w tej organizacji”, a w art. 54 nie ma już żadnej organizacji
69. Ustawa o funduszach promocji produktów rolno-spożywczych art. 7 ust. 2 pkt 1: dochodami funduszy promocji są
    „wpłaty, o których mowa w art. 3 ust. 1, 2 i 6a”; od 1.08.2019 jedyne wpłaty na Fundusz Promocji Roślin
    Oleistych są w art. 3 ust. 2a
70. (drobne) Ustawa o uzyskiwaniu tytułu specjalisty w dziedzinach mających zastosowanie w ochronie zdrowia art. 46
    pkt 11: rozporządzenie określa „wysokość wynagrodzenia za wykonywanie czynności kontrolnych, o którym mowa w
    art. 25 ust. 4”, a wynagrodzenie członków zespołu kontrolnego jest w art. 25 ust. 14 pkt 1; ust. 4 to …
71. (drobne) Ustawa o pracy na morzu art. 18 ust. 9: opłata za audyt agencji zatrudnienia 200 zł „dla agencji
    zatrudniającej do 2 pracowników” i 500 zł „dla agencji zatrudniającej od 2 do 5 pracowników”; agencja z dwoma
    pracownikami mieści się w obu przedziałach
72. (drobne) Ustawa o postępowaniu kompensacyjnym w podmiotach o szczególnym znaczeniu dla polskiego przemysłu
    stoczniowego art. 118 ust. 2: odszkodowanie 30 000 zł przy stażu „więcej niż 5 lat, lecz mniej niż 10 lat”, 45
    000 zł przy „więcej niż 10 lat, lecz mniej niż 25 lat”, 60 000 zł przy „więcej niż 25 lat”; staż równo 10 …
73. (drobne) Ustawa o towarach paczkowanych art. 29 ust. 3: importer butelek miarowych informuje o zmianach danych
    dyrektora okręgowego urzędu miar „właściwego ze względu na siedzibę albo miejsce zamieszkania producenta”;
    zgłoszenie z ust. 1 składa do urzędu właściwego dla importera
74. Ustawa o zapobieganiu oraz zwalczaniu zakażeń i chorób zakaźnych art. 19 ust. 2a: szczepienie w aptece i
    badanie kwalifikacyjne farmaceuty „podlegają finansowaniu ze środków Funduszu”, a „Fundusz” to w tej ustawie od
    27.01.2022 Fundusz Kompensacyjny Szczepień Ochronnych (art. 17a ust. 1)
75. (drobne) Ustawa o produktach biobójczych art. 44 ust. 3: przy odnowieniu pozwolenia na taki sam produkt (ust. 2
    pkt 3 lit. h) opłata jest jednocześnie pobierana „za ocenę kompletności wniosku oraz za jego ocenę
    merytoryczną” (pkt 1: „lit. a, c, d, f–h, j oraz k”) i „uzależniona od zakresu oceny” (pkt 2: „lit. b, e oraz
    h”)
76. Ustawa o rynku mocy art. 85 ust. 2 pkt 5: kara pieniężna dla operatora za „nieopublikowanie wyników aukcji
    wstępnych w terminie, o którym mowa w art. 9 ust. 8”, a art. 9 ust. 8 to termin 7 dni na poinformowanie
    uczestnika o przyjęciu oferty; termin publikacji wyników (5 dni roboczych) jest w art. 9 ust. 9
77. (drobne) Ustawa o krajowym systemie cyberbezpieczeństwa art. 93 ust. 11 pkt 1: mechanizm korygujący dotyczy
    identyfikacji „podmiotów kluczowych i podmiotów ważnych” oraz analizy podmiotów „pod kątem uznania ich za
    operatora usługi kluczowej”; po nowelizacji NIS2 ustawa nie zna już operatorów usług kluczowych
78. (drobne) Ustawa o środkach nadzwyczajnych ograniczających ceny energii elektrycznej, rozdział o składce
    solidarnościowej: art. 29a ust. 3 odsyła do „dochodu, o którym mowa w ust. 2 ust. 1 pkt 2”, a art. 29b ust. 3
    do „zakresów określonych w ust. 12 pkt 1”, choć art. 29b ma cztery ustępy
79. (drobne) Ustawa o Centralnym Porcie Komunikacyjnym art. 120s ust. 2: przy zgodzie na zwolnienie z zakazu
    pozwolenie na budowę wydaje się na podstawie miejscowego planu, a „Przepisu art. 120m ust. 7 pkt 1 nie stosuje
    się”; art. 120m ust. 7 pkt 1 dotyczy wniosku o rezerwację, a wyłączenie miejscowego planu jako podstawy …
80. (drobne) Ustawa o wspieraniu nowych inwestycji art. 2 pkt 5 i 6: definicje kryteriów są zamienione; „kryteria
    jakościowe” odsyłają do przepisów wydanych na podstawie art. 14 ust. 3 pkt 3 (szczegółowe kryteria ilościowe),
    a „kryteria ilościowe” do pkt 2 (jakościowe)
81. Prawo pocztowe art. 37 ust. 4b: w stanach nadzwyczajnych i epidemii zawiesza się obowiązek pokwitowania odbioru
    przesyłki kurierskiej „wynikający z art. 3 pkt 19 lit. e”, a definicja przesyłki kurierskiej ma od 4.11.2022
    tylko lit. a–d
82. Ustawa o Prokuratorii Generalnej art. 82 ust. 2: asystent radcy musi spełniać „warunki, o których mowa w art.
    54 ust. 1 pkt 1–3 i 5”, a art. 54 ust. 1 nie ma punktów (to zdanie o naborze); warunki są w art. 54 ust. 2
83. Ustawa o KAS art. 278c ust. 3: do kontroli agentów rozliczeniowych stosuje się m.in. „art. 97 ust. 4”, który
    jest uchylony; bliźniaczy art. 49aab ust. 3 w tym samym miejscu wyliczenia odsyła do art. 97a ust. 6
84. (drobne) Ustawa o ewidencji ludności art. 44a ust. 6 pkt 17: wniosek o PESEL zawiera adnotację o wyniku
    „weryfikacji, o której mowa w ust. 20”, a ust. 20 wyłącza odwołanie od decyzji; weryfikację danych w rejestrze
    Straży Granicznej reguluje ust. 16
85. Prawo geologiczne i górnicze art. 210 ust. 3: osoby z dawnymi kwalifikacjami mogą wykonywać czynności „o
    których mowa w art. 53 ust. 1 pkt 5 lit. a” (mierniczy), „pkt 6 lit. a” (geolog) itd., a art. 53 ust. 1 nie ma
    liter, mierniczy to dziś pkt 4, geolog pkt 5, geofizyk pkt 6
86. (drobne) Ustawa o konsultantach w ochronie zdrowia art. 8a ust. 2: „Przepisy ust. 8b stosuje się odpowiednio”;
    art. 8a ma dwa ustępy, chodzi o art. 8b (zastępstwo konsultanta)
87. (drobne) Ustawa o grach hazardowych art. 15 ust. 1g: minister zatwierdza „regulamin, o którym mowa w lit. 1d”;
    chodzi o ust. 1d
88. (drobne) Ustawa o timeshare art. 12 pkt 1 i art. 17 ust. 1 pkt 3: przedsiębiorca informuje o prawie i terminie
    odstąpienia „zgodnie z przepisami art. 24 i art. 25”, a art. 24 dotyczy obowiązku zawiadomienia o zbyciu praw;
    odstąpienie reguluje rozdział 5 (art. 25 i nast.)
89. Ustawa o Funduszu Dróg Samorządowych art. 36w ust. 4 i 5: dofinansowanie zadań powodziowych udziela się „na
    podstawie listy, o której mowa w ust. 1”, a ust. 1 dotyczy oceny wniosków; listę sporządza się na podstawie
    ust. 3 (podział w ust. 3b)
90. Ustawa o udzielaniu pomocy publicznej w celu ratowania lub restrukturyzacji przedsiębiorców art. 30 ust. 3 pkt
    1 lit. a: przedsiębiorca przedkłada „plan restrukturyzacji, o którym mowa w art. 42 ust. 2”, a art. 42 ust. 2
    dotyczy oznaczenia grupy kapitałowej we wniosku; plan restrukturyzacji to art. 42 ust. 6
91. (drobne) Ustawa o Funduszu Medycznym art. 6 ust. 7: zdanie wstępne obejmuje subfundusze „o których mowa w ust.
    4 pkt 1–3”, a pkt 1 wyliczenia dotyczy subfunduszy „ust. 4 pkt 1, 2 i 5”
92. Prawo pocztowe art. 126 ust. 1 pkt 8: kara pieniężna za stosowanie opłat za usługi powszechne „przekraczających
    maksymalne roczne poziomy tych opłat” oraz wyższych niż w cenniku objętym „zgodą” Prezesa UKE; mechanizm
    (decyzja z art. 55 i zgoda z art. 58) uchylono w 2022 r.
93. (drobne) Ustawa o udziale RP w SIS i VIS art. 16 ust. 2 pkt 1: minister ma dostęp „do wykazu zarejestrowanych
    przypadków, o których mowa w art. 27 ust. 1 pkt 10”, a rejestrowanie przypadków dostępu do danych to art. 27
    ust. 1 pkt 9 (pkt 10 to współdziałanie z organami)
94. (drobne) Ustawa deweloperska (ochrona praw nabywcy, DFG), załącznik (wzór prospektu), przypis 7: wysokość
    składki „zgodnie z art. 48 ust. 6”, stawkę określa akt „wydany na podstawie art. 48 ust. 8”; chodzi o art. 49
    ust. 6 i art. 49 ust. 8 (art. 48 ust. 6 to koszty obsługi Funduszu, ust. 8 to przejście roszczeń)
95. (drobne) Ustawa o sejmowej komisji śledczej art. 19a ust. 4: poprawki do „projektu stanowiska, o którym mowa w
    ust. 1”, a ust. 1 dotyczy sprawozdania; projekt stanowiska przedkłada przewodniczący według ust. 3
96. (drobne) Ustawa o bezpieczeństwie żywności i żywienia art. 41 ust. 3: uprawnienia klasyfikatorów grzybów i
    grzyboznawców „określają przepisy wydane na podstawie art. 44 pkt 4” (skup, przechowywanie, sprzedaż), a
    warunki uzyskiwania uprawnień to art. 44 pkt 6
97. Ustawa o odpadach art. 236 ust. 3: „Do czasu wydania przepisów, o których mowa w art. 68 ust. 1”, sprzedawca
    odpadów i pośrednik w obrocie odpadami niebędący posiadaczami nie prowadzą ewidencji odpadów niebezpiecznych;
    art. 68 jest uchylony, więc warunek końca zwolnienia nie może się spełnić, a art. 66 ust. 3 nakłada na te …
98. (drobne) Ustawa o międzynarodowym przemieszczaniu odpadów art. 13 ust. 3: kopie „zezwolenia, o którym mowa w
    ust. 1”, a ust. 1 ustala tylko właściwość GIOŚ; zezwolenie wstępne udziela się według ust. 2
99. (drobne) Ustawa o czasie pracy kierowców art. 8 ust. 4: „Zastosowanie rozkładu czasu pracy, wskazanego w ust.
    1” nie może naruszać prawa do odpoczynku; ust. 1 definiuje dobę, a rozkład (indywidualny, z różnymi godzinami
    rozpoczynania pracy) wprowadza ust. 2
100. (drobne) Ustawa o wsparciu finansowym armatorów śródlądowych art. 10 ust. 4: „Negatywną opinię do wniosku o
    udzielenie kredytu preferencyjnego wydaje się”, gdy „nie jest zasadne przyznanie armatorowi umorzenia części
    kredytu”; cały art. 10 dotyczy opinii do wniosku o umorzenie (tak też ust. 1, 3 i 5)
101. (drobne) Ustawa o wytwarzaniu i obrocie bronią art. 21 ust. 3: koncesja zawiera pouczenie o obowiązku
    „powiadomienia organu koncesyjnego o podjęciu działalności … w terminie 6 miesięcy”, a art. 27 ust. 1 każe
    działalność podjąć w 6 miesięcy (pkt 1), a zawiadomić o jej podjęciu w 14 dni (pkt 2; sankcja w art. 24 ust. 3
    pkt 3)
102. Ustawa o zawodzie tłumacza przysięgłego art. 27: sąd przesyła Ministrowi Sprawiedliwości odpis orzeczenia „o
    karze określonej w art. 21 ust. 2 pkt 4” „w celu skreślenia tłumacza przysięgłego z listy”; od 30.11.2015 pkt 4
    to zawieszenie prawa wykonywania zawodu, a pozbawienie (podstawa skreślenia z art. 12 pkt 4) to pkt 5
103. (drobne) Ustawa o nasiennictwie art. 44 ust. 4: akredytowane laboratoria oceniają materiał innego prowadzącego
    obrót „wskazanego w decyzji o udzieleniu akredytacji, o której mowa w art. 78 ust. 1”, a art. 78 ust. 1 dotyczy
    akredytacji kwalifikatorów i próbobiorców (wojewódzki inspektor); akredytacji laboratorium udziela …
104. (drobne) Ustawa o ochronie danych osobowych przetwarzanych w związku z zapobieganiem i zwalczaniem
    przestępczości art. 46 ust. 6: o wyznaczeniu osoby zastępującej inspektora zawiadamia się Prezesa UODO „w trybie
    określonym w ust. 10”, a ust. 10 dotyczy zmian danych i odwołania inspektora; tryb zawiadomienia o wyznaczeniu
    (14 …
105. (drobne) Ustawa o bezpieczeństwie osób przebywających na obszarach wodnych art. 27 ust. 4: przy ponownym
    przekazaniu protokołu kontroli do podpisania „Przepis art. 23 stosuje się odpowiednio”, a art. 23 ustanawia
    nadzór ministra nad ratownictwem wodnym; o podpisaniu protokołu i zastrzeżeniach mówi art. 27 ust. 2
106. (drobne) Ustawa o mikroorganizmach i organizmach genetycznie zmodyfikowanych art. 14a ust. 5: „W przypadku
    niewyrażenia opinii, o której mowa w ust. 4, w terminie tam wskazanym”; opinię zgłaszającego i 7-dniowy termin
    reguluje ust. 3, ust. 4 terminu nie zawiera
107. (drobne) Ustawa o Radzie Fiskalnej (DU/2025/39) art. 5 ust. 1 pkt 1 lit. b: Minister Finansów stosuje się do
    ocen „zawartych w dokumentach, o których mowa w art. 4 pkt 5 lit. a oraz c”; art. 4 dzieli się na ustępy, chodzi
    o art. 4 ust. 1 pkt 5 (lit. a tego samego przepisu podaje to poprawnie)
108. (drobne) Ustawa o transporcie kolejowym art. 22 ust. 6a: Prezes UTK przywraca zawieszoną licencję maszynisty,
    „jeżeli jej posiadacz uzyskał orzeczenie lekarskie, o którym mowa w ust. 5”; ust. 5 dotyczy wydania licencji na
    10 lat według wzoru UE, a orzeczenie lekarskie (badania lekarskie i psychologiczne) reguluje ust. 2c
109. (drobne) Ustawa o udziale RP w SIS i VIS art. 44: osoby z dostępem do KSI muszą być przeszkolone „w sposób
    określony w przepisach wydanych na podstawie art. 25 ust. 3”; art. 25 ust. 3 dotyczy nadawania uprawnień
    użytkownikom, a rozporządzenie o sposobie szkoleń wydaje się na podstawie art. 25 ust. 11
110. (drobne) Ustawa o realizowaniu usług społecznych przez centrum usług społecznych art. 15: centrum międzygminne
    lub metropolitalne może świadczyć usługi gminie „innej niż będąca stroną porozumienia, o którym mowa w art. 10
    pkt 2 i 3”; art. 10 pkt 3 nie przewiduje żadnego porozumienia (to przekazanie usług przez miasto powyżej …
111. (drobne) Prawo komunikacji elektronicznej art. 270 ust. 3: w decyzji zmieniającej umowę o dostępie do
    multipleksu Prezes UKE może zmienić „umowę o dostępie lub decyzję, o której mowa w art. 182 ust. 1 i art. 188”;
    to decyzje w sporach o dostęp telekomunikacyjny (dział III rozdział 3), którego art. 264 do multipleksu wprost
    nie …
112. (drobne) Ustawa o substancjach zubożających warstwę ozonową oraz o niektórych fluorowanych gazach
    cieplarnianych art. 48 pkt 8: kara za niespełnienie wymogów kontroli szczelności „o których mowa w
    rozporządzeniu (WE) nr 1516/2007, w odniesieniu do stacjonarnych systemów ochrony przeciwpożarowej”; 1516/2007
    dotyczy urządzeń …
113. (drobne) Ustawa o inwestycjach w zakresie budowy Muzeum Westerplatte art. 10 ust. 5: do zawiadomień o wszczęciu
    postępowania i doręczeń postanowień stosuje się ust. 1–3 „z wyłączeniem obowiązku zawiadamiania w drodze
    obwieszczenia w prasie lokalnej”; ust. 1 przewiduje obwieszczenie wyłącznie w prasie o zasięgu ogólnopolskim, …
114. Ustawa o zasadach zarządzania mieniem państwowym art. 25 ust. 3 pkt 2 lit. b: do wniosku o opinię Rady do spraw
    spółek z udziałem Skarbu Państwa kandydat do rady nadzorczej dołącza dokument potwierdzający „spełnianie jednego
    z wymogów, o których mowa w art. 19 ust. 1 pkt 1 lit. a–j”; od 29.02.2020 art. 19 ust. 1 pkt 1 ma też …
115. (drobne) Ustawa o opodatkowaniu wyrównawczym jednostek składowych grup międzynarodowych i krajowych
    (DU/2024/1685) art. 16 ust. 3 pkt 6: skorygowane podatki kwalifikowane pomniejsza się o niezapłacony podatek
    bieżący „w ciągu 3 lat podatkowych od zakończenia roku podatkowego … zgodnie z art. 96 ust. 3”, a art. 96 ust.
    3, do …
116. Ustawa o świadczeniach odszkodowawczych przysługujących w razie wypadku lub choroby pozostających w związku ze
    służbą art. 14 ust. 1 i art. 37 ust. 2–3: podwyższyć albo przyznać odszkodowanie w szczególnie uzasadnionym
    przypadku może (wśród innych organów) „Szef Kancelarii Sejmu”, ale wniosek w tej sprawie organ przedstawia …
117. (drobne) Ustawa o kierujących pojazdami art. 115 ust. 1a: „Rejestr przedsiębiorców prowadzących ośrodek
    doskonalenia nauki jazdy jest prowadzony w systemie teleinformatycznym …”; w ustawie jest tylko „ośrodek
    doskonalenia techniki jazdy” (63 wystąpienia), a ust. 1 tego artykułu mówi o rejestrze przedsiębiorców
    prowadzących …
118. (drobne) Ustawa o lasach art. 21a ust. 2 i przepisy wprowadzające ustawę o zasadach zarządzania mieniem
    państwowym (DU/2016/2260) art. 121 pkt 1: to samo przedsiębiorstwo państwowe nazwano „Biuro Urządzania Lasu i
    Geodezji Leśnej z siedzibą w Warszawie” (brzmienie nadane art. 7 ustawy wprowadzającej, obowiązujące w ustawie o
    …
119. (drobne) Ustawa o Sieci Badawczej Łukasiewicz art. 69 ust. 6: Prezes zamieszcza w BIP „roczną informację o
    umorzeniach … do końca miesiąca następującego po zakończeniu kwartału”; termin pochodzi z art. 34i ust. 6, gdzie
    informacja jest kwartalna, i dla informacji rocznej nie wyznacza jednoznacznego dnia
120. (drobne) Ustawa o rejestracji i ochronie nazw pochodzenia, oznaczeń geograficznych oraz gwarantowanych
    tradycyjnych specjalności (DU/2023/588) art. 19 ust. 3: minister sprawdza wniosek o cofnięcie rejestracji „w
    terminie 14 dni od dnia otrzymania krajowego sprzeciwu”; w postępowaniu o cofnięcie rejestracji nie ma krajowego
    …
121. (drobne) Ustawa o obowiązkach przedsiębiorców w zakresie gospodarowania niektórymi odpadami oraz o opłacie
    produktowej art. 2 pkt 9: „opłata produktowa” to opłata wnoszona „w przypadku nieosiągnięcia wymaganego poziomu
    odzysku i recyklingu”, a art. 12 ust. 2 pkt 3 nalicza ją także za nieosiągnięcie poziomu zbierania (narzędzia …
122. Ustawa o szczególnych rozwiązaniach w zakresie przeciwdziałania wspieraniu agresji na Ukrainę (DU/2022/835)
    art. 1 pkt 2 i art. 6 ust. 1 pkt 2: wobec osób z listy krajowej stosuje się środki z art. 2 i 9 rozporządzenia
    269/2014 „z wyłączeniem art. 8, art. 12 i art. 16”, a kara pieniężna grozi temu, kto wobec osoby z tej listy …
123. Ustawa o bezpieczeństwie morskim art. 127 ust. 2 pkt 3: kara pieniężna grozi armatorowi lub kapitanowi, który
    „nie przekazuje kapitanowi portu informacji dotyczących identyfikacji statku, portu przeznaczenia,
    przewidywanego czasu przybycia …”, a art. 87 ust. 1 nakłada obowiązek przekazania tych informacji „właściwemu …
124. (drobne) Ustawa o zawodzie fizjoterapeuty: skrót „CEM” występuje 58 razy (m.in. art. 49 ust. 5: opłata „na
    konto CEM” za PESFZ, art. 51 ust. 1, art. 58 ust. 1), a ustawa nigdzie go nie wprowadza ani nie rozwija; pełna
    nazwa „Centrum Egzaminów Medycznych” nie pada w tekście ani razu
125. (drobne) Ustawa o wsparciu rozwoju kompetencji cyfrowych nauczycieli (DU/2023/1369) art. 23 ust. 4: sprzedawca
    dołącza oświadczenie, że laptop jest fabrycznie nowy i „wyprodukowany nie wcześniej niż 9 miesięcy od dnia
    sprzedaży”; dosłownie oznacza to produkcję co najmniej 9 miesięcy po sprzedaży, czego nie da się spełnić; …
126. (drobne) Ustawa o pomocy państwa skierowanej do armatorów jednostek pływających (DU/2025/1540) art. 8 ust. 2:
    kwota wsparcia zależy od objętości jednostki V w przedziałach „od 25 V do mniejszej niż 50 V” (pkt 3) i „powyżej
    50 V” (pkt 4); dla jednostki o objętości równej dokładnie 50 V ustawa nie wyznacza kwoty
127. (drobne) Ustawa o wspieraniu rodziców w aktywności zawodowej i wychowaniu małego dziecka „Aktywny rodzic”
    (DU/2024/858) art. 30 ust. 1 pkt 1 lit. b: we wniosku o świadczenie „aktywnie w domu” opiekun faktyczny podaje,
    czy osoba ubiegająca się o świadczenie „aktywni rodzice w pracy” pracuje za granicą; lit. a tego samego …
128. (drobne) Ustawa o inwestycjach w zakresie budowy strzelnic realizowanych przez uczelnie (DU/2023/1906) art. 10
    ust. 3: obwieszczenie i zawiadomienie o decyzji zawierają pouczenie o terminie „do wniesienia odwołania od
    decyzji o ustaleniu lokalizacji inwestycji”; ust. 1 dotyczy doręczenia „decyzji o zezwoleniu na realizację …
129. (drobne) Ustawa o organizacji i trybie postępowania przed Trybunałem Konstytucyjnym art. 26 ust. 7, art. 28
    ust. 2 i art. 30 ust. 2: Prezes Trybunału działa „po zasięgnięciu opinii Dyrektora Służby Prawnej Trybunału”;
    ustawa ustanawia tylko „Dyrektora Biura Służby Prawnej Trybunału” (art. 24 ust. 2 pkt 1, art. 25), a „Służby …
130. (drobne) Ustawa o przygotowaniu i realizacji inwestycji w zakresie elektrowni szczytowo-pompowych
    (DU/2023/1113) art. 15 ust. 4: inspektor nadzoru budowlanego przeprowadza obowiązkową kontrolę w 14 dni od
    wniosku o pozwolenie na użytkowanie, ale o jej terminie zawiadamia inwestora „w terminie 7 dni od dnia
    otrzymania wniosku o …
131. (drobne) Ustawa o grach hazardowych art. 36 pkt 4: wniosek o zezwolenie na salon gry bingo pieniężne lub
    zakłady wzajemne zawiera dane m.in. „osób mających sprawować zarząd nad kasynem gry”; brzmienie skopiowano z
    art. 35 pkt 4 (wniosek o koncesję na kasyno), w salonie bingo ani przy zakładach wzajemnych kasyna nie ma
132. (drobne; po audycie to nie sprzeczność, tylko brak kontroli limitu łącznego) Ustawa o szczególnych rozwiązaniach służących ochronie odbiorców paliw gazowych (DU/2022/202) art. 20 ust. 1–2:
    „maksymalny łączny limit wydatków Funduszu Wypłaty Różnicy Ceny” wynosi 10 000 000 000 zł, a limity roczne z
    ust. 2 to 10 mld zł (2022) + 2 mld zł (2023) + 1 mld zł (2024) = 13 mld zł; od tekstu ogłoszonego (Dz. U. …
133. (drobne) Ustawa o zawodach lekarza i lekarza dentysty art. 19ia: dwie kolejne jednostki oznaczono jako „2.”
    (uprawnienia zespołu kontrolnego oraz „Do kontroli, o której mowa w ust. 1, stosuje się art. 19i ust. 3–9”), po
    nich są ust. 3 i 4; tak w tekście ogłoszonym nowelizacji DU/2020/2345 (od 1.01.2021)
134. (drobne) Ustawa o udzielaniu pomocy publicznej w celu ratowania lub restrukturyzacji przedsiębiorców art. 5
    ust. 1: „Pomoc może być udzielana, jeżeli: 1) przedsiębiorca … nie otrzymał tej pomocy; 2) od dnia otrzymania
    pomocy upłynęło co najmniej 10 lat; 3) od dnia otrzymania pomocy nie upłynęło co najmniej 10 lat”; wyliczenie …
135. (drobne) Ustawa o finansowym wspieraniu produkcji audiowizualnej (DU/2019/50) art. 20 ust. 5 i 5a: w przypadku
    z ust. 3 (wezwanie do zmodyfikowanego kosztorysu) 28-dniowy termin z ust. 1 biegnie według ust. 5 „od dnia
    złożenia przez wnioskodawcę zmodyfikowanego kosztorysu”, a według dodanego ust. 5a „od dnia złożenia przez …
136. (drobne) Ustawa o pracowniczych programach emerytalnych art. 40 ust. 2 pkt 7: likwidacja programu może nastąpić
    w przypadku „nieprzystąpienia do programu osoby uprawnionej przez okres co najmniej 12 miesięcy od dnia jego
    utworzenia”; „osoba uprawniona” to według art. 2 pkt 12 osoba, która otrzyma środki po śmierci …
137. (drobne) Ustawa o medycynie laboratoryjnej (DU/2022/2280) art. 105 ust. 5, art. 128 ust. 3 pkt 1 i 3, art. 134
    pkt 2, art. 141: w postępowaniu w przedmiocie odpowiedzialności zawodowej diagnostów ustawa mówi o „sądzie
    dyscyplinarnym”, „postępowaniu dyscyplinarnym” i „odpowiedzialności dyscyplinarnej”, choć ustanawia tylko …
138. (drobne) Ustawa o nadzorze makroostrożnościowym nad systemem finansowym (DU/2015/1513) art. 51 ust. 2 i 4a:
    przy wskaźniku bufora ryzyka systemowego do 3 % powiadomienie ESRB przekazuje się „nie później niż miesiąc przed
    dniem określenia tego wskaźnika” (ust. 2), a dodany ust. 4a każe każde powiadomienie z ust. 1 pkt 1 …
139. (drobne) Prawo o ustroju sądów powszechnych art. 100 § 2 i art. 200 § 2: uposażenie sędziego w stanie spoczynku
    liczy się od wynagrodzenia zasadniczego i „dodatku za wysługę lat”, a ustawa ustanawia tylko „dodatek za
    długoletnią pracę” (art. 91 § 7, 10 użyć); dwie nazwy jednego składnika, w tym w przepisie o wysokości …
140. (drobne) Ustawa o nasiennictwie art. 32 ust. 2 pkt 2 i ust. 3 pkt 2 wobec ust. 6: dyrektor COBORU odmawia wpisu
    odmiany regionalnej albo amatorskiej, jeżeli „zachowujący odmianę nie uiścił opłaty za badania OWT; do opłaty za
    badania OWT stosuje się art. 24 ust. 1”, a ust. 6 stanowi, że dla tych odmian „nie pobiera się …
141. (drobne) Ustawa o tachografach art. 31: technik warsztatu co najmniej raz na 2 lata składa Prezesowi GUM
    „oświadczenia, o których mowa w art. 28 ust. 3 pkt 1 i 2”; art. 28 ust. 3 pkt 1 to oświadczenia z art. 11 ust. 2
    pkt 3 lit. a i b, a pkt 2 to zaświadczenie o ukończeniu podstawowego szkolenia, które nie jest …
142. Ustawa o publicznym transporcie zbiorowym art. 81 i art. 81a ust. 1: dwa obowiązujące przepisy o tej samej
    treści, „Przewoźnik lub operator publicznego transportu zbiorowego wykonujący przewozy w transporcie kolejowym
    stosuje kasy rejestrujące, o których mowa w art. 57 ust. 1”, z różnymi datami: „od dnia 1 stycznia 2026 …
143. (drobne) Ustawa o bonie ciepłowniczym (DU/2025/1302) art. 19 ust. 1: limit wydatków „w latach 2026–2036 wynosi
    889 400 000 zł, w tym:” i wyliczenie kończy się na „10) w 2035 r. – 0 zł”; roku 2036 brak (suma pozycji
    2026–2035 zgadza się z kwotą łączną); tak od tekstu ogłoszonego
144. (drobne) Ustawa o wyposażeniu morskim art. 21 ust. 2: kara dla producenta, „który nie dopełnia obowiązków w
    zakresie dołączania do tego wyposażenia morskiego: 1) informacji umożliwiających jego identyfikację, 2)
    informacji umożliwiających identyfikację wyposażenia morskiego”; oba punkty mówią to samo (obowiązki producenta
    …
145. Ustawa o prawach konsumenta art. 15 ust. 3 wobec art. 21 ust. 2 i art. 36 pkt 1 lit. b: przy umowie zawartej
    poza lokalem przedsiębiorstwa żądanie rozpoczęcia świadczenia przed upływem terminu odstąpienia obejmuje tylko
    usługi, wodę i energię cieplną, a przy umowie na odległość (art. 21 ust. 2) także gaz i energię …
146. Ustawa o ochronie zabytków i opiece nad zabytkami art. 118 ust. 1: wykroczenie popełnia, „kto bez pozwolenia
    umieszcza na zabytku wpisanym do rejestru: urządzenie techniczne, tablicę reklamową lub urządzenie reklamowe […]
    lub napis”, a od 3.06.2026 takie umieszczenie wymaga tylko zgłoszenia wojewódzkiemu konserwatorowi …
147. (drobne) Ustawa o Służbie Więziennej art. 208f ust. 1: świadczenie motywacyjne przysługuje po osiągnięciu „1)
    25 lat służby, ale niewięcej niż 28 lat i 6 miesięcy – w wysokości 1500 zł miesięcznie, albo 2) 28 lat i 6
    miesięcy służby – w wysokości 2500 zł miesięcznie”; przy dokładnie 28 latach i 6 miesiącach spełnione są …
148. (drobne) Ustawa o gospodarce nieruchomościami art. 68 ust. 1 pkt 11 wobec art. 67 ust. 4: bonifikatę udziela
    się „od ceny ustalonej zgodnie z art. 67 ust. 3”, m.in. przy sprzedaży „podmiotom, o których mowa w art. 61 ust.
    1” (przedstawicielstwa dyplomatyczne i urzędy konsularne), a art. 67 ust. 4 stanowi, że „przepisów …
149. (drobne) Ustawa o wspieraniu rozwoju usług i sieci telekomunikacyjnych art. 29k ust. 1: dane do SIDUSIS
    aktualizuje się do 10. dnia kolejnego miesiąca m.in. przy dostępie „w niewięcej niż 50 000 punktach adresowych”,
    albo w każdy piątek przy dostępie „w niemniej niż 50 000 punktach adresowych”; podmiot z dokładnie 50 000 …
150. (drobne) Ustawa o likwidacji delegatur terenowych ministra właściwego do spraw Skarbu Państwa (DU/2012/459)
    art. 7 i 9: dyrektorzy delegatur przekazują wojewodzie dokumentację „do dnia 30 kwietnia 2012 r.”, a art. 9
    stanowi, że art. 7 „wchodzi w życie po upływie 14 dni od dnia ogłoszenia”; ustawę ogłoszono 27.04.2012, więc …
151. (drobne) Ustawa o charakterystyce energetycznej budynków (DU/2014/1200) art. 46 i 52: właściciele i zarządcy
    przekazują kopie świadectw „w terminie 3 miesięcy od dnia ogłoszenia niniejszej ustawy” (ogłoszona 8.09.2014), a
    art. 46 nie jest wśród wyjątków z art. 52 i wszedł w życie po 6 miesiącach od ogłoszenia; termin …
152. (drobne) Ustawa o kuratorach sądowych art. 106 ust. 4: „Rada Ministrów określi mnożniki wynagrodzenia
    zasadniczego kuratorów na podstawie art. 14 ust. 7”, a art. 14 ust. 7 upoważnia do tego Ministra Sprawiedliwości
    w drodze rozporządzenia; przepis przejściowy wskazuje inny organ niż przepis, na który się powołuje (historii …
153. (drobne) Ustawa o świadczeniu wspierającym (DU/2023/1429) art. 70 ust. 1: limit wydatków „w latach 2023–2033”
    wynosi 2140,79 mln zł, a oba wyliczenia (część 44 i część 85) kończą się na 2032 r.; suma pozycji 2023–2032
    (27,60 + 2113,19 mln zł) równa się kwocie łącznej, roku 2033 brak (ten sam typ co #143)

Poza liczbą: urzędowy tekst jednolity Prawa farmaceutycznego (od DU/2016/2142 do DU/2026/612) w art. 31 ust. 1a
zachowuje „decyzji ministra właściwego do spraw zdrowia”, choć DU/2011/451 zastąpiła te wyrazy w każdym przypadku
wyrazami „Prezes Urzędu”.

### D8: odesłania do aktów UE, które już nie obowiązują (30)

Każde cytowanie aktu UE w obowiązujących ustawach sprawdzone w EUR-Lex (CELLAR); do listy trafiły tylko odesłania
działające (nie historyczne), po przeczytaniu przepisu i sprawdzeniu, czy akt uchylający każe czytać stare
odesłania przez tabelę korelacji. Numeracja do #31 (#9 i #15 to jedna sprawa). Szczegóły w `d8_findings.md`.

1. Sieć Badawcza Łukasiewicz art. 34k (dodany w 2023 r.): 966/2012 (31.12.2018); sankcja: nie; korelacja: nie
    badano.
2. Obligacje art. 15; Kodeks morski art. 354: 44/2001 (10.01.2015); sankcja: nie; korelacja: tak.
3. Przeciwdziałanie narkomanii art. 35, 40 (brzmienie z 2015 r.): 1277/2005 (30.06.2015); sankcja: nie; korelacja:
    nie badano.
4. Prawo celne art. 67 ust. 4 (brzmienie z 2016 r.): 1225/2009 (20.07.2016); sankcja: nie; korelacja: tak, ten sam
    numer.
5. Prekursory materiałów wybuchowych; Policja 145j; IH: 98/2013 (1.02.2021); sankcja: tak, karny art. 12–13;
    korelacja: tak, ale zmieniony zakres.
6. Ochrona roszczeń pracowniczych art. 2, 6, 7, 17: 1346/2000 (26.06.2017); sankcja: nie; korelacja: nie badano.
7. Prawo farmaceutyczne art. 2 pkt 13: 2377/90 (6.07.2009); sankcja: nie; korelacja: nie badano.
8. Bezpieczeństwo żywności art. 3 ust. 3 pkt 17: 258/97 (1.01.2018); sankcja: nie; korelacja: nie badano.
10. F-gazy i SZWO (cała ustawa); zapobieganie zanieczyszczaniu morza: 1005/2009, 517/2014 (11.03.2024); sankcja:
    tak, karny art. 52; kara dla armatora; korelacja: tak.
11. Ochrona cudzoziemców (Dublin, Eurodac); cudzoziemcy; SIS/VIS: 604/2013, 603/2013 (1.07.2026; CELLAR:
    11.06.2026); sankcja: nie; korelacja: częściowo.
12. Prawo lotnicze, PAŻP: 551/2004 (1.12.2024), 549 i 550/2004 (2.12.2026), 552/2004; sankcja: tak, kary pieniężne
    art. 209c; korelacja: częściowo.
13. Giełdy towarowe art. 55d, 58a–59c: 1031/2010 art. 37–42 (2019); sankcja: tak, karny do 8 lat; korelacja:
    częściowo.
14. Oznaczenia geograficzne (DU/2023/588): 1151/2012, skreślenia w 2019/787 (13.05.2024); sankcja: nie; korelacja:
    częściowo.
15. Drogi publiczne, elektromobilność, specustawa (TEN-T): 1315/2013 (18.07.2024); sankcja: nie; korelacja: tak,
    ale nowe mapy.
16. Prawo farmaceutyczne, dawny tryb weterynaryjny: 2001/82 (28.01.2022), 1999/468 (1.03.2011); sankcja: nie;
    korelacja: nie badano.
17. Zwierzęta domowe w podróży; IW art. 31: 576/2013 (21.04.2026); sankcja: tak, grzywna art. 85 ust. 1a;
    korelacja: częściowo (art. 34–35 bez odp.).
18. ARiMR art. 5 ust. 2 (drobne): 70/2001 (2008); sankcja: nie; korelacja: nie.
19. Ochrona granicy, Straż Graniczna (Frontex, EUROSUR): 2007/2004, 863/2007 (2016), 1052/2013; sankcja: nie;
    korelacja: częściowo (863/2007 bez).
20. Prawo energetyczne (gaz): 715/2009 (5.02.2025); sankcja: tak, kara art. 56 ust. 1 pkt 1e; korelacja: tak.
21. Bezpieczeństwo żywności, dział V (kontrole urzędowe): 882/2004 (14.12.2019), 1881/2006; sankcja: tak, kara art.
    103 ust. 1 pkt 6; korelacja: tak.
22. Jakość handlowa art. 40 ust. 4; ochrona zwierząt 12j: 543/2008 (9.03.2026); sankcja: tak, wykroczenie;
    korelacja: tak.
23. Prawo energetyczne art. 56 ust. 1 pkt 40–41 (REMIT): 1348/2014 (29.04.2026); sankcja: tak, kary pieniężne;
    korelacja: ogólna, bez tabeli.
24. Prawo lotnicze art. 128a–128c, 209l; PAŻP: 1034/2011, 1035/2011 (2.01.2020), 2096/2005; sankcja: tak, kara
    pieniężna; korelacja: brak.
25. UOKiK art. 32a, ADR art. 8, imprezy turystyczne art. 42: 524/2013 (20.07.2025), platforma zlikwidowana;
    sankcja: nie; korelacja: nie dotyczy.
26. Przeciwdziałanie praniu pieniędzy art. 4, 148: 2015/847 (30.12.2024); sankcja: tak, kary administracyjne;
    korelacja: tak, ale nowe obowiązki bez sankcji.
27. Elektromobilność art. 68a ust. 1 pkt 3, 68e pkt 2: 661/2009 (6.07.2022); sankcja: nie; korelacja: ogólna,
    wskazuje inne definicje.
28. Wytwarzanie i obrót bronią art. 44, 47e, 63, 84, 109: 1106/2012 (1.01.2021); sankcja: tak, karny art. 135;
    korelacja: brak.
29. Administrowanie obrotem z zagranicą art. 39a: 245/2001 (2008), następca 507/2008 (2016); sankcja: tak, kara 60
    % wartości celnej; korelacja: urwana na 2016/1237.
30. Międzynarodowe przemieszczanie odpadów, cała ustawa, art. 32: 1013/2006 (stosowane do 21.05.2026); sankcja:
    tak, kary do 1 000 000 zł; korelacja: tak (zał. XIII 2024/1157).
31. Rybołówstwo morskie art. 35–37, 79, 82 i in. (23 odesłania): 404/2011 (10.01.2026, część do 2027–2028);
    sankcja: tak, punkty i cofnięcie licencji; korelacja: brak.

Najmocniejsze: #24 (Prawo lotnicze, kary pieniężne na uchylonych 1034/2011 i 1035/2011, bez korelacji), #28
(broń, przepis karny art. 135 na 1106/2012, art. 47e dopisany już po uchyleniu), #29 (kara 60 % wartości celnej
na łańcuchu aktów urwanym w 2016 r.), #31 (rybołówstwo morskie, punkty i licencje na 404/2011). Korelacja w akcie
uchylającym łagodzi część pozostałych, dlatego kolumna „korelacja” jest podana przy każdej pozycji.

### D9: wady ustaw opisane w orzeczeniach (27)

Źródła: SAOS (sądy powszechne do 12.2026, SN do 2016, TK do 2015) i od #16 zbiory JuDDGES (NSA i WSA do początku 2025 r., KIO, Portal Orzeczeń). Frazy o błędach
ustawodawcy → 6446 orzeczeń → SubQ Snap → SubQ Savant (zarzut i porównanie z obecnym tekstem ustawy) → lektura.
Pozycja trafia tu tylko wtedy, gdy przeczytany jest fragment uzasadnienia i obecny przepis. Metoda i odrzucone
w `d9_findings.md`.

1. Kredyt konsumencki art. 5 pkt 13: odesłanie do ustawy z 2000 r. uchylonej w 2014 r. (SR Szczecin-Centrum, III C 352/23).
2. Ustawa o ARiMR art. 40 ust. 1: wyłączenie art. 239 ustawy o finansach publicznych z 2005 r., nieobowiązującej od 2010 r. (SA w Warszawie, I ACa 268/13: „ustawodawca przeoczył konieczność dokonania odpowiedniej korekty”).
3. Rejestr sprawców przestępstw na tle seksualnym art. 29 i 30: dwa sąsiednie przepisy o treści „nie dającej się ze sobą pogodzić” (SA w Krakowie, II AKz 201/18).
4. Kodeks pracy art. 291 § 2¹: przedawnienie roszczenia z art. 61¹ liczone od „wiadomości o szkodzie”, której art. 61¹ nie wymaga (SR Warszawa Praga-Płd., VI P 558/14: „niedopatrzenie ustawodawcy”).
5. (drobne) Karta Nauczyciela art. 88 ust. 1: „okres zatrudnienia”, pojęcie nieobecne w przepisach emerytalnych od 1991 r. (SO w Szczecinie, VI U 2102/18).
6. (drobne) Ustawa o rozwiązywaniu sporów zbiorowych art. 20 ust. 1: „zakład pracy” po zmianie k.p. z 1996 r. (SA w Gdańsku, I ACa 540/12).
7. (drobne) Nieuczciwe praktyki rynkowe art. 12 ust. 1 pkt 4: konsument „może żądać … żądania” (SR Warszawa-Mokotów, I C 3130/13).
8. Ustawa o uznaniu za nieważne orzeczeń wobec represjonowanych art. 8a ust. 1: daty pasują tylko do ćwiczeń rezerwy, nie do zasadniczej służby (SA we Wrocławiu, II AKa 194/24).
9. Emerytury pomostowe art. 21: dosłowny ust. 2 czyniłby ust. 1 „przepisem martwym” (SO w Gliwicach, VIII U 86/25).
10. Zasoby naturalne kraju art. 7: rekompensaty „na podstawie odrębnych przepisów”, których od 2001 r. nie uchwalono (SN I CSK 547/11 i NSA, za SR Warszawa-Śródmieście I C 21/13).
11. (drobne) Własność lokali art. 25 ust. 1a: brak początku terminu zaskarżenia uchwały podjętej w trybie mieszanym, który dopuszcza art. 23 ust. 1 (SA w Krakowie I ACa 1289/16, SO w Toruniu, SO w Piotrkowie Tryb.).
12. (drobne, historyczne) Ustawa covidowa art. 15zs² ust. 2 i 8: wnioskodawca oświadcza faktyczną przeważającą działalność, a ZUS ocenia ją tylko według REGON z 30.09.2020 (SA w Poznaniu, III AUa 38/22: „niespójność i nieracjonalność tej regulacji”).
13. (drobne) K.p.k. art. 51 § 1: „organ” reprezentuje pokrzywdzonego, choć art. 49 § 2 obejmuje spółki osobowe, które organów nie mają (SA w Katowicach, II AKa 492/17: „niedostosowania treści art. 51 § 1 k.p.k. do zmienionej treści 49 § 2”).
14. (drobne) Prawo łowieckie art. 33 ust. 6: „kasacja nie przysługuje” w sprawie cywilnej, wpisane w 2014 r., dziewięć lat po zastąpieniu kasacji skargą kasacyjną (SO w Ostrołęce, I Ca 387/15).
15. (drobne, relikt) Prawo wekslowe art. 38 zd. 2 i art. 107: przedstawienie weksla „w izbie rozrachunkowej”, którą wskazuje rozporządzenie Ministra Skarbu z 1936 r. (SO w Łodzi, III Ca 1494/13: „przepis martwy”).

16. (drobne) Pzp art. 226 ust. 1 pkt 5: bez zastrzeżenia art. 87 ust. 2 pkt 3 art. 223 ust. 2 pkt 3 „byłby przepisem martwym” (KIO 3348/21).
17. Przekształcenie użytkowania wieczystego art. 13 ust. 1: „literalne odczytywanie … prowadzi do wewnętrznej sprzeczności” (NSA I OSK 2120/22 i I OSK 2227/22, marzec 2024).
18. (drobne) Utrzymanie czystości art. 9n i 9x: obowiązek na „podmiocie odbierającym”, kara dla „przedsiębiorcy odbierającego” (WSA w Poznaniu II SA/Po 544/23).
19. CIT art. 7b ust. 1 pkt 1 lit. m i pkt 1a: ten sam przychód w dwóch kategoriach, „błąd legislacyjny” (WSA w Gliwicach I SA/Gl 715/24).
20. (drobne) Ordynacja podatkowa art. 80 § 3: „termin do zwrotu nadpłaty” zamiast terminu wygaśnięcia prawa (WSA w Gdańsku I SA/Gd 706/24).
21. Prawo bankowe art. 105 ust. 1 pkt 2 lit. e niedostosowane do postępowań KAS in rem: „ustawodawca zapomniał o dokonaniu stosownych zmian” (WSA w Opolu I SA/Op 328/23).
22. Prawo budowlane art. 51 ust. 7: odesłanie pomija ust. 1 pkt 3 (projekt zamienny), „ewidentna omyłka ustawodawcy” w co najmniej 8 orzeczeniach z lat 2007–2018 (m.in. NSA II OSK 273/16).
23. Podatki lokalne art. 3 ust. 5: część nieruchomości po wyodrębnieniu lokali zostaje nieopodatkowana, „oczywisty błąd legislacyjny”, który „tylko ustawodawca może zmienić” (NSA II FSK 647/11, II FSK 497/15; 18 orzeczeń 2010–2017).
24. (drobne) Planowanie przestrzenne art. 37 ust. 1: opłata za „zbycie”, wysokość „na dzień sprzedaży” (NSA II OSK 302/08 i ok. 18 orzeczeń 2006–2021).
25. (drobne) Ochrona gruntów rolnych art. 4 pkt 20: „drogi zakładowe” i „drogi wiejskie” w rozumieniu ustawy o drogach publicznych, która takich kategorii nie zna (WSA w Bydgoszczy II SA/Bd 877/21).
26. (drobne, relikt) Ustawa o stosunku Państwa do Kościoła Katolickiego art. 55: „podatek wyrównawczy” i „fundusz gminny”, zniesione w 1992 r. (NSA II FSK 576/05).

27. (drobne, relikt) K.p.a. art. 145 § 1 pkt 8: wznowienie po „uchyleniu lub zmianie” decyzji, bez stwierdzenia nieważności wprowadzonego w 1980 r. (WSA w Gorzowie Wlkp. II SA/Go 626/05, za SN III ARN 21/96).

Ponad jedna trzecia wad opisanych przez sądy administracyjne jest już usunięta albo uchylona (weryfikacja z obecnym
tekstem: 155 usuniętych i 65 uchylonych wobec 279 aktualnych, z czego 185 to luki).

Potwierdzenie D8 #5: Sąd Apelacyjny we Wrocławiu (24.07.2025, II AKa 97/23) utrzymał wyeliminowanie art. 12 ustawy
o prekursorach materiałów wybuchowych z kwalifikacji czynu, bo przepis odsyła do uchylonego rozporządzenia 98/2013:
„Nie można jednak koniecznej zmiany zastępować wykładnią”.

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
