# D9: ile razy sąd sam pisze o błędzie ustawodawcy (oczyszczone liczby)

Źródło: wycięte fragmenty orzeczeń (data/d9/passages*.jsonl), nie pełne teksty, więc to dolna granica w zbiorze.
Snap rozstrzyga, czy zdanie jest głosem sądu (`court_says` ≥ 0,5 i `who` = court), cytatem strony czy zaprzeczeniem.
Liczone orzeczenia, deduplikacja po sygnaturze w obrębie źródła.

## saos: 747 orzeczeń z frazą, sąd sam stwierdza błąd: 216 (sygnatur: 216; odjęte: formułka o wykładni 4, seria spraw o wynagrodzenia sędziów 153)
- kto mówi: {'court': 524, 'party': 97, 'denied': 81, 'other': 45}
- blad_legislacyjny: z frazą 121, głos sądu 43
- zapomnial_przeoczyl: z frazą 191, głos sądu 67
- niekonsekwencja: z frazą 323, głos sądu 99
- wadliwa_legislacja: z frazą 118, głos sądu 7
- głos sądu wg roku: 1993: 1, 1995: 2, 1996: 1, 2001: 2, 2002: 2, 2004: 3, 2005: 2, 2006: 3, 2008: 7, 2009: 4, 2010: 3, 2011: 5, 2012: 6, 2013: 11, 2014: 10, 2015: 15, 2016: 8, 2017: 7, 2018: 9, 2019: 9, 2020: 7, 2021: 12, 2022: 5, 2023: 9, 2024: 40, 2025: 25, 2026: 8

## nsa: 2722 orzeczeń z frazą, sąd sam stwierdza błąd: 796 (sygnatur: 796; odjęte: formułka o wykładni 2, seria spraw o wynagrodzenia sędziów 0)
- kto mówi: {'denied': 533, 'court': 1434, 'other': 73, 'party': 682}
- blad_legislacyjny: z frazą 1409, głos sądu 182
- zapomnial_przeoczyl: z frazą 766, głos sądu 340
- niekonsekwencja: z frazą 385, głos sądu 216
- wadliwa_legislacja: z frazą 178, głos sądu 65
- głos sądu wg roku: 1992: 1, 1993: 1, 1995: 2, 1996: 1, 1998: 1, 1999: 1, 2000: 2, 2001: 6, 2003: 1, 2004: 12, 2005: 51, 2006: 32, 2007: 70, 2008: 27, 2009: 43, 2010: 34, 2011: 64, 2012: 51, 2013: 35, 2014: 45, 2015: 58, 2016: 21, 2017: 39, 2018: 42, 2019: 21, 2020: 33, 2021: 35, 2022: 30, 2023: 14, 2024: 22, 2025: 1

## kio: 17 orzeczeń z frazą, sąd sam stwierdza błąd: 5 (sygnatur: 5; odjęte: formułka o wykładni 0, seria spraw o wynagrodzenia sędziów 0)
- kto mówi: {'party': 2, 'court': 8, 'denied': 4, 'other': 3}
- blad_legislacyjny: z frazą 3, głos sądu 0
- zapomnial_przeoczyl: z frazą 6, głos sądu 2
- niekonsekwencja: z frazą 7, głos sądu 3
- wadliwa_legislacja: z frazą 1, głos sądu 0
- głos sądu wg roku: 2010: 1, 2017: 1, 2018: 1, 2019: 2

## court: 31 orzeczeń z frazą, sąd sam stwierdza błąd: 15 (sygnatur: 15; odjęte: formułka o wykładni 0, seria spraw o wynagrodzenia sędziów 0)
- kto mówi: {'court': 21, 'party': 4, 'other': 3, 'denied': 3}
- blad_legislacyjny: z frazą 10, głos sądu 3
- zapomnial_przeoczyl: z frazą 9, głos sądu 5
- niekonsekwencja: z frazą 6, głos sądu 5
- wadliwa_legislacja: z frazą 7, głos sądu 2
- głos sądu wg roku: 2012: 1, 2013: 1, 2016: 1, 2018: 2, 2019: 1, 2020: 4, 2021: 2, 2022: 1, 2023: 2

## Uwagi

- Kontrola ręczna 13.12: z 6 losowych pozytywów NSA/WSA 5 trafnych (1 to formułka o wykładni, której filtr nie złapał);
  z 4 losowych negatywów z „błędem legislacyjnym” wszystkie trafnie odrzucone (cytat strony, zaprzeczenie, wzmianka o usuniętym błędzie).
- Surowa fraza „błąd legislacyjny” w NSA/WSA: 1409 orzeczeń, z czego głos sądu tylko ok. 180. Reszta to strony, organy i zaprzeczenia.
- Seria SAOS 2024–2025 (ok. 150 orzeczeń sądów pracy) to sprawy sędziów o wynagrodzenia (ustawy okołobudżetowe 2021–2022):
  spór konstytucyjny, nie błąd redakcyjny; odjęta. Temat politycznie wrażliwy, poza narracją.
- „Głos sądu” nie znaczy „wada nadal istnieje”: ponad 1/3 wad opisanych przez NSA/WSA ustawodawca już usunął (d9_findings.md, partia 5).
- NSA/WSA tylko do początku 2025 r. (zbiór JuDDGES); SAOS bez sądów administracyjnych.
