# Notatki do wystąpienia: „Konkurencja i symbioza”

**Autorzy:** Tomasz Perek, Jakub Sałaciński  
**Przedmiot:** Modelowanie matematyczne w biologii i medycynie (UKSW, 2026)  
**Docelowy czas:** ok. 19–22 minut (wymóg: 15–25 min; 21 slajdów $\approx$ 1 min/slajd).

---

## 1. Harmonogram i podpowiedzi do mówienia (slajd po slajdzie)

### Część I — Wprowadzenie i Konkurencja (~11 min)
1. **Slajd 1 (0:30) — Tytułowy:** Przywitanie, przedstawienie tematu — przechodzimy od układu drapieżnik–ofiara do dwóch innych fundamentalnych relacji międzygatunkowych: konkurencji i symbiozy.
2. **Slajd 2 (0:50) — Mapa oddziaływań i plan:** Krótko omów znaki w tabeli. Zaznacz różnicę terminologiczną: w biologii symbioza to szersze pojęcie, ale w klasycznych modelach populacyjnych mówimy o relacji $(+, +)$, czyli mutualizmie.
3. **Slajd 3 (1:15) — Model konkurencji (równania + schemat):** Wyjdź od znanego równania logistycznego Verhulsta (pętle wewnętrzne na schemacie). Podkreśl, *dlaczego iloczyn $N_1 N_2$*: częstość losowych spotkań dwóch populacji jest proporcjonalna do $N_1 N_2$.
4. **Slajd 4 (1:00) — Ubezwymiarowienie i poprawność:** Wytłumacz „po ludzku”: mierzymy w ułamku pojemności środowiska ($x_i = 1$ to 100%). Znikają $K_1, K_2$, a $a_{12}, a_{21}$ porównujemy wprost z $1$. Podkreśl poprawność biologiczną: nieujemność i ograniczoność przez równanie logistyczne (bo $-a_{ij}x_j \le 0$).
5. **Slajd 5 (1:15) — Intuicja graficzna izoklin i punktów krytycznych:** Przejdź od lewej do prawej po 3 rysunkach! Najpierw sama czerwona linia (ruch tylko w lewo/prawo, na linii pionowo), potem niebieska (ruch tylko w górę/dół, na linii poziomo), a w trzecim panelu złożenie obu: gdzie się przecinają, obie pochodne są $0$ — mamy punkt krytyczny!
6. **Slajd 6 (1:00) — Równania izoklin i punkty krytyczne:** Przekładamy rysunek ze slajdu 5 na proste wzory. Zwróć uwagę na warunek dodatniości $(\bar{x}_1, \bar{x}_2)$: dla obu $a_{ij} < 1$ liczniki i mianownik są dodatnie, a dla obu $a_{ij} > 1$ liczniki $(1 - a_{ij})$ i mianownik $(1 - a_{12}a_{21})$ są ujemne, więc ilorazy nadal są dodatnie!
7. **Slajd 7 (1:15) — Macierz Jacobiego i stabilność:** Wskaż najpierw 3 ikonki u góry (węzeł stabilny przyciąga, siodło miesza kierunki, węzeł niestabilny odpycha). Zwróć uwagę na biologiczny sens $a_{12} \gtrless 1$ i na fakt, że w konkurencji 2 gatunków nie ma oscylacji ($\Delta > 0$). Krótko wyjaśnij pominięcie $a_{ij}=1$.
8. **Slajd 8 (1:15) — Przypadek 1: Wykluczenie ($a_{21} < 1 < a_{12}$):** **Ważne przy pierwszym portrecie fazowym!** Zaznacz, że na lewym wykresie *nie ma osi czasu* — punkt jedzie po strzałkach od pomarańczowej kropki w obszarze A (oba rosną), przecina czerwoną izoklinę, wchodzi w obszar B ($x_1$ spada do zera) i dojeżdża do $(0,1)$. Pokaż ten sam „garb” na czerwonej krzywej $x_1(t)$ po prawej. Wspomnij o symetrii dla $a_{12} < 1 < a_{21}$.
9. **Slajd 9 (1:15) — Przypadek 2: Bistabilność ($a_{12}, a_{21} > 1$):** Wytłumacz oba terminy: *bistabilność* = dwa możliwe stany końcowe, decyduje start; *separatrysa* (fioletowa przerywana) = granica stref zwycięstwa. Pokaż start A (pomarańczowa gwiazdka $\to$ wygrywa $x_1$) i start B (morski kwadrat $\to$ wygrywa $x_2$).
10. **Slajd 10 (1:00) — Przypadek 3: Koegzystencja ($a_{12}, a_{21} < 1$):** Każdy gatunek mocniej przeszkadza sam sobie niż rywalowi. Wszystkie strzałki z wnętrza zbiegają do $(\bar{x}_1, \bar{x}_2)$ z $\bar{x}_1, \bar{x}_2 < 1$.
11. **Slajd 11 (1:10) — Zasada Gausego i przykłady:** Zbierz wnioski w tabeli (w 3 na 4 scenariusze ktoś ginie!). Opowiedz eksperyment Gausego wskazując probówki (ta sama nisza vs podział na górę/dół probówki) oraz analogię rynkową dwóch firm bez specjalizacji.

### Część II — Symbioza, naprawa modelu i podsumowanie (~10 min)
12. **Slajd 12 (1:00) — Budowa układu symbiozy i typy mutualizmu:** Uprzedź zmianę oznaczeń: *wracamy do $N_1, N_2$, żeby widzieć pojemności $K_1, K_2$*. Pokaż dodatnie sprzężenie zwrotne na schemacie oraz różnicę między mutualizmem **fakultatywnym** (ten układ) a **obligatoryjnym** ($-1$ zamiast $+1$).
13. **Slajd 13 (1:15) — Geometria izoklin i warunek równowagi:** Pokaż oba rysunki nachyleń po lewej: izokliny są **rosnące**; przecinają się dokładnie wtedy, gdy czerwona jest bardziej stroma ($b_{12}b_{21}K_1K_2 < 1$). Wyeksponuj główny wniosek po prawej: **$\bar{N}_1 > K_1$ i $\bar{N}_2 > K_2$**!
14. **Slajd 14 (1:00) — Stabilność w symbiozie:** Krótko omów tabelę Jacobiego. Kluczowa intuicja: punkty $(K_1, 0)$ i $(0, K_2)$ są **zawsze siodłami** — pojawienie się nawet garstki partnera odpycha układ od osi w stronę współpracy.
15. **Slajd 15 (1:00) — Przypadek 1: Stabilna koegzystencja:** Pokaż na prawym wykresie kropkowany poziom $K_1 = K_2 = 2{,}0$ i jak obie krzywe stabilizują się blisko dwukrotnie wyżej ($3{,}75$ i $3{,}50$).
16. **Slajd 16 (1:15) — Przypadek 2: Mechanizm „wybuchu”:** Wyjaśnij różnicę między $e^t$ a wybuchem w skończonym czasie (asymptota pionowa). Przejdź przez dowód symetryczny ($\dot{N} > \gamma N^2 \implies y(t) = \frac{N_0}{1-\gamma N_0 t}$). Podkreśl, że to wada modelu (*„orgia wzajemnej dobroczynności”* wg R. Maya).
17. **Slajd 17 (0:50) — Wykres wybuchu:** Brak przecięcia izoklin po lewej, gwałtowna ucieczka do asymptoty $t^* \approx 1{,}47$ po prawej (wcześniej niż górne oszacowanie $\bar{t} \approx 3{,}33$).
18. **Slajd 18 (1:15) — Naprawa wybuchu (Holling II):** Najpierw pokaż mały wykresik po prawej: liniowe $b_{ij}N_j$ rośnie bez końca, a zielona krzywa Hollinga II ma sufit $b_{ij}/c_{ij}$. Podkreśl, że dolny wykres zrobiono dla **tych samych dużych $b_{12}=b_{21}=0{,}8$**, które na slajdzie 17 wybuchały — teraz izokliny zakrzywiają się do asymptot $6$ i układ stabilizuje się w $(4{,}59;\, 4{,}59)$.
19. **Slajd 19 (1:00) — Zastosowania symbiozy:** Mikrobiom człowieka i mikoryza w biologii/medycynie oraz symbioza przemysłowa i relacje firmy–banki z pracy Yukalova, Yukalovej i Sornette'a.
20. **Slajd 20 (1:00) — Podsumowanie:** Szybkie porównanie konkurencja vs. symbioza w tabeli i 3 główne wnioski.
21. **Slajd 21 (0:15) — Bibliografia:** Podziękowanie za uwagę i zaproszenie do pytań.

---

## 2. Odpowiedzi na trudne pytania z sali / od prowadzącego

### Pytanie 1 (Slajd 7): „Skąd wiadomo, że w konkurencji (i symbiozie) nie ma oscylacji — przecież samo $\operatorname{tr} < 0$ i $\det > 0$ dopuszcza stabilne ognisko (spirale)?”
**Odpowiedź:** Sprawdzamy wyróżnik równania charakterystycznego $\Delta = (\operatorname{tr} J)^2 - 4\det J$.  
W punkcie $(\bar{x}_1, \bar{x}_2)$ konkurencji mamy $\operatorname{tr} = -(r_1\bar{x}_1 + r_2\bar{x}_2)$ oraz $\det = r_1 r_2 \bar{x}_1 \bar{x}_2(1 - a_{12}a_{21})$, więc:
$$\Delta = (r_1\bar{x}_1 + r_2\bar{x}_2)^2 - 4 r_1 r_2 \bar{x}_1 \bar{x}_2(1 - a_{12}a_{21}) = (r_1\bar{x}_1 - r_2\bar{x}_2)^2 + 4 r_1 r_2 a_{12} a_{21} \bar{x}_1 \bar{x}_2 > 0.$$
Ponieważ $\Delta > 0$, obie wartości własne są **zawsze rzeczywiste** — układ nigdy nie wpada w oscylacje (analogiczny rachunek daje $\Delta > 0$ dla symbiozy).

### Pytanie 2 (Slajdy 16–17): „W dowodzie wyszło $\bar{t} = \frac{1}{\gamma N_0} \approx 3{,}33$. Czemu na wykresie populacja wybucha już w $t^* \approx 1{,}47$?”
**Odpowiedź:** $\bar{t} = 3{,}33$ to **górne oszacowanie**, bo w dowodzie odrzuciliśmy dodatni składnik $+rN$ (biorąc $\dot{N} > \gamma N^2$). Dokładne rozwiązanie równania Bernoulliego $\dot{N} = rN + \gamma N^2$ daje:
$$t^* = \frac{1}{r}\ln\!\left(1 + \frac{r}{\gamma N_0}\right) = \ln\!\left(1 + \frac{1}{0{,}3}\right) = \ln\!\left(\frac{13}{3}\right) \approx 1{,}466 < 3{,}33.$$

### Pytanie 3 (Slajd 16): „Co się dzieje na granicy $b_{12}b_{21}K_1K_2 = 1$, gdy parametry NIE są symetryczne?”
**Odpowiedź:** Nachylenia obu izoklin są równe ($\frac{1}{b_{12}K_1} = b_{21}K_2$), więc izokliny są równoległe i tworzą nieskończony pas. Trajektorie wchodzą w ten pas, gdzie $N_2 \approx b_{21}K_2 N_1 + \text{const}$, co znosi człony kwadratowe — populacje rosną do nieskończoności, ale **bez wybuchu w skończonym czasie** (co najwyżej wykładniczo).

### Pytanie 4 (Slajd 12): „Jak zmienia się portret fazowy w mutualizmie obligatoryjnym?”
**Odpowiedź:** Punkt $(0, 0)$ staje się **stabilny**, a na osiach znikają punkty $(K_1, 0)$ i $(0, K_2)$. W pierwszej ćwiartce pojawia się próg (siodło z separatrysą): poniżej progu oba gatunki **wymierają** (efekt Allee), dopiero powyżej progu zaczynają wspólnie rosnąć.

### Pytanie 5 (Slajd 18): „Co oznaczają kropkowane linie na poziomie $6$ w Hollingu II i skąd pewność, że izokliny zawsze się przetną?”
**Odpowiedź:** Gdy $N_2 \to \infty$, korzyść $\frac{b_{12}N_2}{1 + c_{12}N_2} \to \frac{b_{12}}{c_{12}} = \frac{0{,}8}{0{,}4} = 2$. Zatem izoklina $\dot{N}_1 = 0$ ma pionową asymptotę $N_1 = K_1(1 + b_{12}/c_{12}) = 6$, a $\dot{N}_2 = 0$ poziomą asymptotę $N_2 = 6$. Skoro czerwona startuje z $(K_1, 0)$ i nie przekracza $N_1 = 6$, a niebieska startuje z $(0, K_2)$ i nie przekracza $N_2 = 6$, z ciągłości muszą się przeciąć w kwadracie $[0, 6]^2$ dla **dowolnie dużych** $b_{ij} > 0$.

### Pytanie 6: „Dlaczego w skryptach Pythona użyliście metody Eulera, a nie np. `scipy.integrate.solve_ivp`?”
**Odpowiedź:** Świadomie zachowaliśmy prosty, przejrzysty schemat Eulera w przód (z małym krokiem $\Delta t = 0{,}01$ dla konkurencji i $\Delta t = 0{,}0005$ przy wybuchu symbiozy), zgodny ze stylem skryptów z zajęć (Python + NumPy + Matplotlib, bez dodatkowych bibliotek).
