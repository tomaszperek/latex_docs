# Mapa źródeł do zagadnień egzaminu licencjackiego z matematyki (UKSW)

Źródło listy pytań: `lista_pytan_egzamin_licencjacki_matematyka.pdf` (166 pytań, 10 działów).
Źródło wykazu podręczników: `zagadnienia/lista_proponowanych_podrecznikow.txt`.

---

## 1. Elementy logiki i teorii mnogości (pytania 1–9)
- **Notatki UKSW:**
  - `zagadnienia/matematyka uksw/sem 1/logika i t. mnogości/Elementy logiki i teorii mnogości.pdf` (S. Turek, 2025/2026) — obejmuje pełny materiał pytań 1–9:
    - Prawa rachunku zbiorów, iloczyn kartezjański: rozdz. 1.3 (s. 3–8)
    - Relacje dwuargumentowe, dziedzina, przeciwdziedzina, odwrotna: rozdz. 2.1 (s. 9)
    - Funkcje, iniekcja/suriekcja/bijekcja, odwrotna, złożenie, obraz/przeciwobraz: rozdz. 2.2 (s. 10–14)
    - Relacje porządku, el. maks./min./najw./najm.: rozdz. 3 (s. 15–19)
    - Relacje równoważności, klasy abstrakcji, zbiór ilorazowy: rozdz. 4 (s. 21–22)
    - Równoliczność, Cantora–Bernsteina: rozdz. 5 (s. 22–27)
    - Przeliczalność $\mathbb{Q}$, nieprzeliczalność $\mathbb{R}$ / $(0,1)$: rozdz. 7 (s. 38–45)
  - *Uwaga weryfikacyjna:* w notatkach wykładowych występują drobne usterki (np. odwrócony zapis $X^Y$ vs $Y^X$ na s. 10, pomyłka $f^{-1}\circ f = \mathrm{id}_{\mathrm{rng}(f)}$ na s. 11, brak założenia $X \neq \emptyset$ w Tw. 30 na s. 38) — każdą definicję i dowód należy weryfikować niezależnie!
- **Istniejące opracowania własne:**
  - `LKZ/main.tex` — porządki częściowe, łańcuchy, elementy maksymalne (pomocnicze do pyt. 5).
- **Sugerowane podręczniki:**
  - W. Guzicki, P. Zakrzewski, *Wykłady ze wstępu do matematyki*, PWN.
  - H. Rasiowa, *Wstęp do matematyki współczesnej*, PWN.

---

## 2. Matematyka dyskretna (pytania 10–17)
- **Notatki UKSW:**
  - `zagadnienia/matematyka uksw/sem 2/dyskretna/Mat dyskr/`:
    - `Wykład sp. 1.pdf`, `Wykład sp.2.pdf`, `Wykład sp. 3.pdf`, `Wykład sp.4.pdf`, `Wykład sp. 5.pdf`
    - `Ciągi rekurencyjne.pdf` (pyt. 15 — ciąg Fibonacciego)
    - `Ćwiczenia 10.05.pdf`
  - `zagadnienia/matematyka uksw/sem 1/logika i t. mnogości/Elementy logiki i teorii mnogości.pdf` — zasada indukcji matematycznej (rozdz. 6.1, Tw. 16, s. 29) i zbiór potęgowy (s. 8, 25).
  - `gramm-schmidt/zrodla/zliczanie_dzielnikow.pdf` (pomocnicze do arytmetyki / pyt. 16–17).
- **Sugerowane podręczniki:**
  - K. A. Ross, C. R. B. Wright, *Matematyka Dyskretna*, PWN, 2012.
  - R. L. Graham, D. E. Knuth, O. Patashnik, *Matematyka Konkretna*, PWN, 2012.

---

## 3. Analiza matematyczna I i II (pytania 18–46)
- **Istniejące opracowania własne (gotowe materiały do skondensowania do ≤ 1 str.):**
  - `min_max/sections/02-monotonicznosc.tex`, `03-ekstrema-lokalne.tex` — **pyt. 34** (monotoniczność i ekstrema lokalne).
  - `min_max/sections/04-wypuklosc-jensen.tex`, `05-wypuklosc-pochodna.tex` — **pyt. 35** (wypukłość, wklęsłość, nierówność Jensena, badanie pochodną).
- **Lokalne źródła i skrypty:**
  - `min_max/zrodla/am-wyklady.pdf` (identyczny z `zagadnienia/matematyka uksw/sem 1/analiza 1/AM_c86d1ff9c02b06645205a0c1e9bab538.pdf`)
  - `min_max/zrodla/analiza-1-2-3-4.pdf`
  - `min_max/zrodla/skryptAM1-2010-11-ver01.010c.pdf`
  - `min_max/zrodla/642568172-Analiza-Matematyczna-1-pdf.pdf`
- **Sugerowane podręczniki:**
  - G. M. Fichtenholz, *Rachunek różniczkowy i całkowy*, t. I–II, PWN.
  - K. Kuratowski, *Rachunek różniczkowy i całkowy*, PWN.
  - F. Leja, *Rachunek różniczkowy i całkowy*, PWN.
  - W. Rudin, *Podstawy analizy matematycznej*, PWN.

---

## 4. Analiza matematyczna III i IV (pytania 47–64)
- **Istniejące opracowania własne:**
  - `Seminarium_Lebesgue/sections/` (`02-podstawowe-pojecia.tex` – `06-wlasnosci-miary.tex`) — **pyt. 57, 58, 59, 60** (ciało, $\sigma$-ciało, miara, miara zewnętrzna, warunek Carathéodory'ego, konstrukcja i własności miary Lebesgue'a w $\mathbb{R}^n$).
- **Notatki UKSW i źródła lokalne:**
  - `zagadnienia/matematyka uksw/sem 3/analiza 3/AM III/` (19 PDF — wykłady i ćwiczenia z AM III: pyt. 47–56).
  - `zagadnienia/matematyka uksw/sem 4/analiza 4/` (20 PDF, w tym `Calculus_On_Manifolds.pdf` — pyt. 56–64).
  - `min_max/zrodla/analiza-1-2-3-4.pdf`.
- **Sugerowane podręczniki:**
  - A. Birkholc, *Analiza matematyczna. Funkcje wielu zmiennych*, PWN.
  - W. Rudin, *Analiza rzeczywista i zespolona*, PWN.
  - M. Spivak, *Analiza na rozmaitościach*, PWN.

---

## 5. Analiza zespolona (pytania 65–84)
- **Notatki UKSW:**
  - `zagadnienia/matematyka uksw/sem 5/AZ/` (`03.10.26.pdf`, `Wyk. 12.12.26.pdf`).
- **Źródła standardowe:**
  - F. Leja, *Funkcje zespolone*, PWN; W. Rudin, *Analiza rzeczywista i zespolona*, PWN; J. Chądzyński, *Wstęp do analizy zespolonej*.

---

## 6. Algebra liniowa i geometria z algebrą liniową (pytania 85–105)
- **Istniejące opracowania własne:**
  - `gramm-schmidt/sections/` (`02-podstawowe-pojecia.tex` – `05-wyznacznik-grama.tex`) — **pyt. 98, 99, 100, 101** (iloczyn skalarny, norma, nierówności trójkąta/Schwarza/równoległoboku, ortogonalizacja Grama–Schmidta, wyznacznik Grama).
- **Notatki UKSW i źródła lokalne:**
  - `zagadnienia/matematyka uksw/sem 2/geometria z algebrą/`:
    - `1. Liniowe przestrzenie euklidesowe.pdf` (pyt. 98–101)
    - `2. Endomorfizmy liniowych przestrzeni euklidesowych.pdf` (pyt. 102–103)
    - `3. Przestrzenie i przeksształcenia afiniczne.pdf` (pyt. 104)
  - `gramm-schmidt/zrodla/` (kompletny zestaw 30 PDF wykładów GAL, w tym: `1.endomorfizmy.pdf`, `2.diagonalizowalnosc.pdf`, `5.afiniczne.pdf`, `10.skalarne.pdf`–`16.izomliniowe.pdf`, `19.samosprzezone.pdf`, `21.dwuliniowe.pdf`–`24.kwadratowe.pdf`, `geometria-z-algebra-liniowa.pdf`, `notatkiawyklad.pdf`).
- **Sugerowane podręczniki:**
  - A. I. Kostrikin, *Wstęp do algebry, Cz. I: Algebra liniowa*, PWN.
  - A. Białynicki-Birula, *Algebra Liniowa z geometrią*, PWN.
  - T. Koźniewski, *Wykłady z algebry liniowej I–II*, WUW.

---

## 7. Algebra (pytania 106–119)
- **Notatki UKSW / źródła lokalne:**
  - `zagadnienia/matematyka uksw/sem 3/algebra/` (katalog pusty — brak lokalnych notatek).
  - `gramm-schmidt/zrodla/GAL2_AM_wielomiany.pdf` (pomocnicze do pyt. 119 — pierścienie wielomianów).
- **Źródła standardowe:**
  - A. I. Kostrikin, *Wstęp do algebry, Cz. I i III*, PWN; J. Rutkowski, *Algebra abstrakcyjna w zadaniach*, PWN; A. Białynicki-Birula, *Algebra*, PWN.

---

## 8. Wprowadzenie do topologii i jej zastosowań (pytania 120–136)
- **Notatki UKSW:**
  - `zagadnienia/matematyka uksw/sem 3/topologia/`:
    - `1. Przestrzenie metryczne.pdf` (pyt. 120–126, 130)
    - `2. Przestrzenie topologiczne.pdf` (pyt. 121–125, 130–131)
    - `3. Odwzorowania ciągłe.pdf` (pyt. 128–129)
    - `Topologia4.pdf` (pyt. 132–133 — zwartość)
    - `5. Przestrzenie zupełne.pdf` (pyt. 134–135 — zupełność, tw. Banacha o punkcie stałym)
    - `6. Przestrzenie spójne.pdf` (pyt. 136 — spójność)
- **Źródła standardowe:**
  - R. Engelking, *Topologia ogólna*, PWN; K. Kuratowski, *Wstęp do teorii mnogości i topologii*, PWN.

---

## 9. Równania różniczkowe zwyczajne (pytania 137–146)
- **Notatki UKSW:**
  - `zagadnienia/matematyka uksw/sem 4/r. różniczkowe/`:
    - `rrz.pdf`, `rrzwyczajne_6c316a1027ef96616c41216e0d0a1787.pdf` (pełny zakres pyt. 137–146)
    - `Egzaminy przykładowe/` (5 JPG — przykładowe zadania)
- **Źródła standardowe:**
  - M. Gewert, Z. Skoczylas, *Równania różniczkowe zwyczajne*; A. Palczewski, *Równania różniczkowe zwyczajne*, WNT.

---

## 10. Rachunek prawdopodobieństwa (pytania 147–159) i Statystyka (pytania 160–166)
- **Notatki UKSW:**
  - `zagadnienia/matematyka uksw/sem 3/rachunek p./Prawd/` (11 PDF — wykłady i ćwiczenia z rachunku prawdopodobieństwa, pyt. 147–159).
  - `zagadnienia/matematyka uksw/sem 4/statystyka/` (`Untitled (2).jpg`).
- **Źródła standardowe:**
  - J. Jakubowski, R. Sztencel, *Wstęp do teorii prawdopodobieństwa*; A. Plucińska, E. Pluciński, *Probabilistyka*, WNT; M. Krzyśko, *Statystyka matematyczna*; J. Koronacki, J. Mielniczuk, *Statystyka*.
