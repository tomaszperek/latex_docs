# Scenariusz wystąpienia: „Konkurencja i symbioza”

**Autorzy:** Tomasz Perek, Jakub Sałaciński  
**Przedmiot:** Modelowanie matematyczne w biologii i medycynie (UKSW, 2026)  
**Docelowy czas:** ok. 20–21 minut *(wymóg: 15–25 min; 21 slajdów, 31 ekranów z animacjami)*  
**Legenda:** `**[KLIK]**` — kolejne kliknięcie w prezentacji (`\pause` / odsłonięcie bloku); `*[wskazówka]*` — gest lub odniesienie do elementu na slajdzie.  
*(Opcjonalny podział na dwie osoby: Osoba 1 — slajdy 1–11, ok. 11 min; Osoba 2 — slajdy 12–21, ok. 9–10 min.)*

---

## Część I — Wprowadzenie i Konkurencja (~11 min)

### Slajd 1 — Tytułowy *(~0:25)*

Dzień dobry państwu. Nazywamy się Tomasz Perek i Jakub Sałaciński i chcielibyśmy dziś opowiedzieć o modelowaniu matematycznym **konkurencji i symbiozy**.

Po znanym układzie drapieżnik–ofiara przyjrzymy się dwóm innym fundamentalnym relacjom międzygatunkowym: gdy dwa gatunki sobie przeszkadzają oraz gdy sobie wzajemnie pomagają. Zobaczymy też, jak zmiana jednego znaku w równaniu całkowicie odmienia dynamikę układu.

---

### Slajd 2 — Oddziaływania międzygatunkowe i plan prezentacji *(~0:50)*

Zacznijmy od mapy oddziaływań między gatunkami $P_1$ i $P_2$. *[wskazać tabelę]* Znak w tabeli określa wpływ jednego gatunku na tempo wzrostu drugiego. Gdy oba gatunki sobie szkodzą — walcząc o ten sam pokarm — mamy **konkurencję**, czyli minus–minus. Gdy oba sobie pomagają — jak zapylacze i rośliny — mamy **mutualizm**, czyli plus–plus.

*[wskazać dolną ramkę]* Krótka uwaga terminologiczna: w biologii *symbioza* bywa pojęciem szerszym, obejmującym wszelkie bliskie współżycie. W modelowaniu populacyjnym symbiozą nazywamy jednak właśnie relację plus–plus, czyli mutualizm.

*[wskazać plan po prawej]* Najpierw omówimy model konkurencji Lotki–Volterry, jego izokliny, stabilność i zasadę Gausego. Potem przejdziemy do symbiozy: efektu wzrostu ponad pojemność, zjawiska „wybuchu” populacji oraz jego naprawy funkcją Hollinga typu II. Na koniec pokażemy zastosowania i krótkie podsumowanie.

---

### Slajd 3 — Model konkurencji Lotki–Volterry: budowa równań *(~1:10)*

Przejdźmy do modelu konkurencji Lotki–Volterry dla dwóch gatunków o liczebnościach $N_1(t)$ i $N_2(t)$, rywalizujących o wspólne zasoby. Wychodzimy od klasycznego równania logistycznego Verhulsta dla każdego gatunku z osobna i dopisujemy w nawiasie człon hamujący ze strony rywala: $-a_{12} N_2 / K_2$ w pierwszym równaniu i symetrycznie $-a_{21} N_1 / K_1$ w drugim.

**[KLIK]**

*[wskazać definicję po lewej]* Tutaj $r_i > 0$ to tempo rozrodczości netto, $K_i > 0$ to **pojemność środowiska**, czyli maksymalna liczebność samotnego gatunku, a $a_{ij} > 0$ to współczynnik konkurencji zewnętrznej, mierzący jak mocno gatunek $P_j$ hamuje $P_i$.

*[wskazać schemat po prawej]* Na schemacie każdy gatunek ma własną pętlę konkurencji wewnątrzgatunkowej oraz strzałkę hamującą od rywala. Po wymnożeniu nawiasu człon oddziaływania zawiera iloczyn $N_1 N_2$ — bo przy losowym mieszaniu się populacji częstość spotkań jest proporcjonalna właśnie do $N_1 N_2$, a przy braku rywala wpływ znika.

---

### Slajd 4 — Ubezwymiarowienie i poprawność biologiczna modelu *(~1:00)*

Aby uprościć analizę, wykonujemy **ubezwymiarowienie**. Zamiast liczyć osobniki w sztukach czy tysiącach, wyrażamy liczebność jako **ułamek pojemności środowiska**: $x_1 = N_1/K_1$ oraz $x_2 = N_2/K_2$. Wtedy jedynka oznacza sto procent możliwości środowiska, a parametry $K_1, K_2$ znikają z równań.

**[KLIK]**

Dostajemy zwartą postać: $\dot{x}_1 = r_1 x_1(1 - x_1 - a_{12}x_2)$ i analogicznie dla $x_2$. Co ważne, współczynniki $a_{12}, a_{21}$ nie zmieniają się, więc możemy je porównywać wprost z jedynką.

*[wskazać prawą kolumnę]* Model jest przy tym w pełni poprawny biologicznie. Dla nieujemnych warunków początkowych rozwiązanie istnieje dla każdego $t \ge 0$ i pozostaje nieujemne. Ponadto człon $-a_{ij}x_j$ jest niedodatni, więc tempo wzrostu jest ograniczone od góry przez równanie logistyczne — stąd $x_i(t) \le \max\{x_i(0), 1\}$. W konkurencji populacje nigdy nie uciekają do nieskończoności.

---

### Slajd 5 — Jak działają izokliny zerowe i punkty krytyczne? *(~1:15)*

Układ jest nieliniowy, więc badamy go jakościowo na płaszczyźnie fazowej za pomocą **izoklin zerowych**. Przejdźmy po tym schemacie od lewej do prawej.

*[wskazać panel 1]* Najpierw rysujemy czerwoną izoklinę $\dot{x}_1 = 0$. Poniżej niej $x_1$ rośnie, więc strzałki idą w prawo; powyżej $x_1$ maleje i strzałki idą w lewo. Na samej czerwonej linii pierwsza populacja chwilowo stoi w miejscu — ruch jest czysto pionowy.

*[wskazać panel 2]* Analogicznie niebieska izoklina to $\dot{x}_2 = 0$: poniżej niej drugi gatunek rośnie w górę, powyżej spada w dół, a na samej linii ruch jest czysto poziomy.

*[wskazać panel 3]* Składając oba rysunki na trzecim panelu, w każdym sektorze od razu widzimy wypadkowy kierunek trajektorii. Natomiast w punkcie przecięcia obu izoklin jednocześnie $\dot{x}_1 = 0$ i $\dot{x}_2 = 0$ — układ zatrzymuje się w **punkcie krytycznym**, czyli w stanie równowagi.

---

### Slajd 6 — Konkurencja: równania izoklin i punkty krytyczne *(~1:00)*

Przełóżmy ten obraz na wzory. *[wskazać lewy górny blok]* Z $\dot{x}_1 = 0$ dostajemy oś $x_1 = 0$ lub czerwoną prostą $x_2 = (1 - x_1)/a_{12}$, a z $\dot{x}_2 = 0$ oś $x_2 = 0$ lub niebieską prostą $x_2 = 1 - a_{21}x_1$. Obie nietrywialne izokliny są prostymi **malejącymi**.

**[KLIK]**

*[wskazać lewy dolny blok]* Zawsze mamy trzy punkty brzegowe: $(0,0)$, gdzie oba gatunki wymierają, oraz $(1,0)$ i $(0,1)$, gdzie przeżywa tylko jeden z nich.

*[wskazać prawą kolumnę]* Czwarty punkt krytyczny $(\bar{x}_1, \bar{x}_2)$ to przecięcie obu prostych: $\bar{x}_1 = \frac{1-a_{12}}{1-a_{12}a_{21}}$ oraz $\bar{x}_2 = \frac{1-a_{21}}{1-a_{12}a_{21}}$. Żeby leżał w pierwszej ćwiartce, liczniki i mianownik muszą mieć ten sam znak. Zachodzi to, gdy oba $a_{ij} < 1$ — wszystko jest dodatnie — albo gdy oba $a_{ij} > 1$, bo wtedy i liczniki, i mianownik są ujemne, więc ilorazy nadal są dodatnie! Gdy jeden parametr jest poniżej, a drugi powyżej $1$, przecięcia w pierwszej ćwiartce nie ma.

---

### Slajd 7 — Konkurencja: badanie stabilności (macierz Jacobiego) *(~1:15)*

Aby zbadać stabilność punktów krytycznych, linearyzujemy układ za pomocą **macierzy Jacobiego** i sprawdzamy znaki jej wartości własnych $\lambda_1, \lambda_2$. *[wskazać 3 ikonki u góry]* Dwie wartości ujemne to **węzeł stabilny**, który przyciąga trajektorie; znaki przeciwne dają niestabilne **siodło**; dwie dodatnie to odpychający **węzeł niestabilny**.

*[wskazać lewy blok]* Z wypisanej macierzy Jacobiego odczytujemy, że $(0,0)$ jest zawsze niestabilny, a stabilność $(1,0)$ i $(0,1)$ zależy od znaków $1 - a_{21}$ oraz $1 - a_{12}$. W punkcie wewnętrznym $(\bar{x}_1, \bar{x}_2)$ ślad jest ujemny, wyznacznik ma znak $1 - a_{12}a_{21}$, a wyróżnik $\Delta$ jest zawsze dodatni — więc wartości własne są rzeczywiste i w konkurencji dwóch gatunków nie ma oscylacji. Dla $a_{12}a_{21} < 1$ to węzeł stabilny, a dla $a_{12}a_{21} > 1$ — siodło.

**[KLIK]**

*[wskazać prawą kolumnę]* Biologicznie $a_{12} < 1$ oznacza, że rywal szkodzi gatunkowi pierwszemu **słabiej** niż jego własny gatunek, a $a_{12} > 1$ — **mocniej**. Pomijając nieistotne w przyrodzie przypadki brzegowe $a_{ij} = 1$, dostajemy dokładnie trzy scenariusze: wykluczenie, bistabilność i koegzystencję.

---

### Slajd 8 — Konkurencja, przypadek 1: Wykluczenie ($a_{21} < 1 < a_{12}$) *(~1:15)*

Pierwszy scenariusz to **wykluczenie** — tutaj dla $a_{12} = 1{,}6$ i $a_{21} = 0{,}5$. Gatunek drugi silnie hamuje pierwszy, sam prawie go nie odczuwając.

*[wskazać lewy wykres]* Zwróćmy uwagę, jak czytać portret fazowy: na osiach **nie ma czasu**, a ruch odbywa się wzdłuż strzałek. Niebieska izoklina leży całkowicie nad czerwoną, więc jedynym stabilnym stanem jest zielony punkt $(0, 1)$. Prześledźmy pomarańczową trajektorię ze startu $(0{,}45;\, 0{,}10)$ w obszarze **A**. Najpierw oba gatunki rosną, potem trajektoria przekracza czerwoną izoklinę do obszaru **B**, gdzie $x_1$ spada do zera, i ostatecznie dojeżdża do $(0, 1)$. W obszarze **C** oba gatunki maleją.

*[wskazać prawy wykres]* Po prawej widać ten sam przebieg w czasie: czerwona krzywa $x_1(t)$ robi charakterystyczny „garb” do około $0{,}6$, po czym ginie, a $x_2(t)$ dochodzi do jedynki. Dla $a_{12} < 1 < a_{21}$ symetrycznie wygrywa gatunek pierwszy.

W przyrodzie tak właśnie amerykańska wiewiórka szara, wydajniej zdobywając pokarm i kryjówki, wypiera wiewiórkę rudą w Wielkiej Brytanii niezależnie od liczebności początkowej.

---

### Slajd 9 — Konkurencja, przypadek 2: Bistabilność ($a_{12} > 1,\; a_{21} > 1$) *(~1:10)*

Drugi scenariusz to **bistabilność**, dla $a_{12} = 1{,}6$ i $a_{21} = 1{,}4$. Oba gatunki szkodzą rywalowi mocniej niż samym sobie.

*Bistabilność* oznacza dwa różne stany stabilne naraz: zielony punkt $(1, 0)$ oraz $(0, 1)$. Izokliny przecinają się w punkcie $(0{,}48;\, 0{,}32)$, ale jest to niestabilne **siodło**. *[wskazać fioletową linię]* Przez siodło biegnie fioletowa **separatrysa** — granica rozdzielająca dwie strefy zwycięstwa.

Zobaczmy dwa starty przy identycznych parametrach. Start A — pomarańczowa gwiazdka $(0{,}74;\, 0{,}28)$ poniżej separatrysy — prowadzi do zwycięstwa gatunku pierwszego, co widać na górnym wykresie po prawej. Start B — morski kwadrat $(0{,}28;\, 0{,}54)$ powyżej — kończy się wygraną gatunku drugiego na dolnym wykresie.

Decyduje więc przewaga na starcie. W naturze dotyczy to na przykład terytorialnych mrówek albo roślin wydzielających toksyny korzeniowe — teren przejmuje gatunek, który pierwszy zdobył przewagę liczebną.

---

### Slajd 10 — Konkurencja, przypadek 3: Koegzystencja ($a_{12} < 1,\; a_{21} < 1$) *(~1:00)*

Trzeci scenariusz to **koegzystencja**, tu dla $a_{12} = 0{,}5$ i $a_{21} = 0{,}6$. Każdy gatunek mocniej przeszkadza sam sobie niż rywalowi.

*[wskazać lewy wykres]* Tym razem punkty $(1, 0)$ i $(0, 1)$ na osiach są siodłami, a wszystkie trajektorie z wnętrza ćwiartki zbiegają do zielonego, globalnie stabilnego węzła $(\bar{x}_1, \bar{x}_2) \approx (0{,}71;\, 0{,}57)$.

*[wskazać prawy wykres]* Nawet przy bardzo nierównym starcie $(0{,}15;\, 0{,}90)$ słabszy początkowo gatunek pierwszy odrabia straty i obie populacje stabilizują się na dodatnich poziomach — choć każdy gatunek osiąga mniej niż samotna pojemność równa jedynce.

W przyrodzie umożliwia to **podział niszy**: na sawannie zebry jedzą twarde, górne części traw, a antylopy gnu młodsze pędy niżej, więc oba stada konkurują głównie we własnym gronie i zgodnie dzielą pastwisko.

---

### Slajd 11 — Zasada konkurencyjnego wykluczania Gausego i przykłady *(~1:10)*

Podsumujmy konkurencję w tabeli. *[wskazać tabelę]* W aż **trzech na cztery** konfiguracje parametrów jeden gatunek ginie; trwała koegzystencja wymaga wyłącznie $a_{12}, a_{21} < 1$.

**[KLIK]**

*[wskazać lewy dolny blok i rysunek probówek]* Ten wniosek potwierdził eksperymentalnie Georgij Gause w 1934 roku na hodowlach pantofelków *Paramecium*. Gdy *P. aurelia* i *P. caudatum* żyły w jednej probówce i jadły ten sam pokarm, *P. aurelia* wyparła rywala. Kiedy jednak połączył *P. caudatum* z *P. bursaria*, gatunki podzieliły probówkę na górę i dół — zmniejszyło to współczynniki $a_{ij}$ i dało koegzystencję.

*[wskazać prawy dolny blok]* Stąd **zasada wykluczania Gausego**: dwa gatunki o zbyt podobnych niszach nie mogą trwale współistnieć — potrzebny jest podział niszy, inaczej jeden wyprze drugiego. Podobnie działa rynek: dwie firmy walczące o identycznego klienta bez specjalizacji kończą monopolem jednej z nich.

---

## Część II — Symbioza, naprawa modelu i podsumowanie (~10 min)

*(Przy prezentacji w dwie osoby — tu naturalnie głos przejmuje druga osoba.)*

### Slajd 12 — Modelowanie symbiozy: układ równań i typy mutualizmu *(~1:00)*

Przejdźmy teraz do drugiej części — do relacji **plus–plus**, czyli **symbiozy**, gdzie obecność partnera pomaga w rozwoju. Uprzedzam drobną zmianę oznaczeń: wracamy do zmiennych $N_1, N_2$, aby bezpośrednio porównywać liczebność z pojemnościami $K_1$ i $K_2$.

*[wskazać równania]* W nawiasach równania logistycznego zamiast minusa wpisujemy teraz **plus**: $+b_{12} N_2$ oraz $+b_{21} N_1$, gdzie $b_{ij} > 0$ mierzy siłę korzyści z obecności partnera.

**[KLIK]**

*[wskazać schemat i oba dolne bloki]* Na schemacie mamy **dodatnie sprzężenie zwrotne** — gatunki wzajemnie się napędzają. Ten układ opisuje **mutualizm fakultatywny**: partnerzy mogą żyć osobno, bo przy $N_2 = 0$ zostaje zwykłe równanie logistyczne dążące do $K_1$. W **mutualizmie obligatoryjnym** — jak u figowców i os albo porostów — jedynkę zastępujemy przez $-1$: bez partnera pochodna jest stale ujemna i gatunek wymiera. Dalej zbadamy klasyczny układ fakultatywny.

---

### Slajd 13 — Symbioza: geometria izoklin i warunek równowagi *(~1:15)*

Wyznaczmy izokliny zerowe układu symbiozy. *[wskazać lewy górny blok]* Oprócz osi dostajemy czerwoną prostą startującą z $(K_1, 0)$ oraz niebieską startującą z $(0, K_2)$. W przeciwieństwie do konkurencji, tutaj obie izokliny są **rosnące**.

*[wskazać oba schematy na dole po lewej]* Spójrzmy na ich geometrię. Na lewym rysunku czerwona izoklina jest bardziej stroma od niebieskiej, więc proste **przecinają się** w pierwszej ćwiartce. Na prawym rysunku niebieska ucieka szybciej — proste rozbiegają się i **nie ma punktu równowagi**.

**[KLIK]**

*[wskazać prawą kolumnę]* Porównując nachylenia $\frac{1}{b_{12}K_1} > b_{21}K_2$, dostajemy kluczowy warunek istnienia równowagi:
$$b_{12} b_{21} K_1 K_2 < 1.$$
Wówczas istnieje dokładnie jeden dodatni stan stacjonarny $(\bar{N}_1, \bar{N}_2)$. Zauważmy, że w obu wzorach ułamki przed $K_1$ i $K_2$ mają licznik większy od jedynki i mianownik z przedziału $(0, 1)$, więc są ostro większe od $1$. Stąd fundamentalny wniosek:
$$\bar{N}_1 > K_1 \quad \text{oraz} \quad \bar{N}_2 > K_2.$$
Współpraca podnosi liczebność obu gatunków **powyżej** ich samotnych pojemności środowiska!

---

### Slajd 14 — Symbioza: macierz Jacobiego i stabilność punktów krytycznych *(~1:00)*

Sprawdźmy stabilność z macierzy Jacobiego, w której wyrazy poza przekątną są teraz dodatnie.

**[KLIK]**

*[wskazać tabelę]* Początek układu $(0, 0)$ pozostaje węzłem niestabilnym. Najciekawsze są jednak punkty na osiach: $(K_1, 0)$ oraz $(0, K_2)$. W pierwszym z nich druga wartość własna wynosi $r_2(1 + b_{21}K_1) > 0$, więc — podobnie jak w $(0, K_2)$ — oba punkty brzegowe są **zawsze siodłami**, niezależnie od parametrów.

Natomiast punkt wewnętrzny $(\bar{N}_1, \bar{N}_2)$ — gdy tylko istnieje, czyli dla $b_{12}b_{21}K_1K_2 < 1$ — ma ujemny ślad, dodatni wyznacznik i dodatni wyróżnik $\Delta$, zatem jest zawsze **węzłem stabilnym**.

*[wskazać dolną ramkę]* Biologicznie oznacza to, że pojawienie się nawet garstki osobników partnera natychmiast odpycha układ od osi w stronę współpracy.

---

### Slajd 15 — Symbioza, przypadek 1: Stabilna koegzystencja ($b_{12}b_{21}K_1K_2 < 1$) *(~1:00)*

Zobaczmy pierwszy przypadek na wykresach dla $b_{12}b_{21}K_1K_2 = 0{,}20 < 1$ oraz $K_1 = K_2 = 2{,}0$.

*[wskazać lewy wykres]* Rosnące izokliny przecinają się w zielonym punkcie stabilnym $(3{,}75;\, 3{,}50)$. Na brzegach dużego prostokąta wokół tego punktu wszystkie strzałki celują do środka, więc każda dodatnia trajektoria — jak pomarańczowa ze startu $(0{,}5;\, 0{,}8)$ — zbiega do stanu współpracy.

*[wskazać prawy wykres]* Na wykresie czasowym po prawej szara kropkowana linia pokazuje samotną pojemność $K = 2{,}0$. Dzięki symbiozie obie populacje stabilizują się blisko dwukrotnie wyżej: na $3{,}75$ i $3{,}50$.

W przyrodzie tak współpracują błazenek i ukwiał na rafie: błazenek odgania drapieżniki, a ukwiał daje mu ochronę — oba gatunki są liczniejsze niż w pojedynkę, ale ogranicza je miejsce na rafie.

---

### Slajd 16 — Symbioza, przypadek 2: „Wybuch” populacji ($b_{12}b_{21}K_1K_2 > 1$) *(~1:15)*

A co się dzieje, gdy współpraca jest bardzo silna i $b_{12}b_{21}K_1K_2 > 1$? Wtedy pojawia się **wybuch populacji w skończonym czasie**.

*[wskazać lewą kolumnę]* Odróżnijmy go od wzrostu wykładniczego $e^t$, który w każdej skończonej chwili ma skończoną wartość. Tutaj izokliny nie przecinają się, a rozwiązanie ucieka do $+\infty$ już w **skończonym czasie** $t^*$, napotykając **asymptotę pionową**. To znana wada prostego modelu — Robert May nazwał ją *„orgią wzajemnej dobroczynności”*. Na samej granicy równej jedynce izokliny są równoległe i w układzie symetrycznym zostaje zwykły wzrost wykładniczy $e^{rt}$.

**[KLIK]**

*[wskazać prawą kolumnę]* Dowód wybuchu w przypadku symetrycznym ($r, K, b > 1/K$, start $N_0 > 0$) jest zaskakująco krótki. Z symetrii mamy jedno równanie $\dot{N} = rN + \gamma N^2$, gdzie $\gamma = r(b - 1/K) > 0$. Ponieważ $rN > 0$, zachodzi $\dot{N} > \gamma N^2$. Równanie pomocnicze $\dot{y} = \gamma y^2$ daje przez rozdzielenie zmiennych $y(t) = \frac{N_0}{1 - \gamma N_0 t}$, które ucieka do $+\infty$ przy $t \to \bar{t} = (\gamma N_0)^{-1}$. Skoro $N(t) \ge y(t)$, populacja wybucha najpóźniej w skończonym czasie $\bar{t}$.

---

### Slajd 17 — Symbioza, przypadek 2: Wykres ucieczki do nieskończoności *(~0:50)*

Spójrzmy na symulację wybuchu dla $r = 1$, $K = 2$ oraz $b = 0{,}8$, gdzie iloczyn wynosi $2{,}56 > 1$.

*[wskazać lewy wykres]* Na portrecie fazowym izokliny rozbiegają się bez przecięcia, a pomarańczowa trajektoria ze startu $(1, 1)$ wraz ze wszystkimi pozostałymi ucieka w prawo i w górę w nieskończoność.

*[wskazać prawy wykres]* Po prawej krzywa gwałtownie strzela do czarnej przerywanej asymptoty w chwili $t^* \approx 1{,}47$ — jeszcze wcześniej niż nasze górne oszacowanie $\bar{t} \approx 3{,}33$.

Przyczyną tego absurdu jest liniowy człon $+b_{12}N_2$, który zakłada nieograniczoną korzyść: gdyby każda kolejna pszczoła bez końca zapylała nowe kwiaty, a te żywiły kolejne roje bez granic, w kilka tygodni jedna łąka pomieściłaby nieskończenie wiele pszczół i kwiatów.

---

### Slajd 18 — Jak naprawić wybuch? Symbioza z nasyceniem (Holling II) *(~1:15)*

Jak naprawić ten błąd? Trzeba nadać korzyści naturalny „sufit”. *[wskazać mały wykresik po prawej]* Liniowy człon $b_{ij}N_j$ zastępujemy zieloną funkcją z **nasyceniem typu Hollinga II**: $\frac{b_{ij} N_j}{1 + c_{ij} N_j}$, która przy małych liczebnościach rośnie liniowo, ale dla dużych $N_j$ dąży do stałego sufitu $b_{ij}/c_{ij}$.

*[wskazać równania i dolne wykresy]* Dzięki temu obie izokliny zakrzywiają się i nie mogą przekroczyć skończonych asymptot $K_i(1 + b_{ij}/c_{ij})$, więc z ciągłości **zawsze muszą się przeciąć**.

Proszę zwrócić uwagę: dolną symulację wykonaliśmy dla **dokładnie tych samych dużych wartości** $b_{12} = b_{21} = 0{,}8$, które przed chwilą wybuchały! Z parametrem $c = 0{,}4$ izokliny dążą do kropkowanych asymptot na poziomie $6$ i przecinają się stabilnie w $(4{,}59;\, 4{,}59)$. Na wykresie czasowym po prawej — ze startu $(1{,}0;\, 0{,}5)$ dla odróżnienia krzywych — obie populacje stabilizują się wysoko ponad $K = 2{,}0$, lecz bez wybuchu. Tak jak pszczoły w sadzie jabłoni: zwiększają plon tylko do zapylenia wszystkich kwiatów, potem kolejne ule nic już nie dodają.

---

### Slajd 19 — Zastosowania modeli symbiozy: od biologii po ekonomię *(~1:00)*

Gdzie jeszcze spotykamy modele symbiozy? *[wskazać lewą kolumnę]* W biologii i medycynie kluczowy jest **mikrobiom człowieka** — ponad dwa tysiące gatunków bakterii jelitowych wspomaga trawienie, produkcję witamin i odporność w zamian za środowisko i pokarm. Równie istotna jest **mikoryza** korzeni roślin z grzybami oraz klasyczne pary jak błazenek i ukwiał czy porosty.

*[wskazać prawą kolumnę]* Jak pokazali Yukalov, Yukalova i Sornette, ten sam formalizm działa też **poza biologią**. W **symbiozie przemysłowej** odpady jednej fabryki, jak para czy granulat, są surowcem dla drugiej. Podobnie modeluje się relacje **firm i banków** czy **badań podstawowych i stosowanych** — i tam również brak nasycenia grozi bańkami. W nowszych pracach łączy się już oba mechanizmy w modele konkurencji wspomaganej mutualizmem.

---

### Slajd 20 — Podsumowanie: konkurencja vs. symbioza *(~1:00)*

Zestawmy na koniec oba modele w tabeli. *[wskazać tabelę]* W konkurencji izokliny są malejące, rozwiązania zawsze ograniczone, a koegzystencja obniża liczebność poniżej pojemności. W symbiozie izokliny są rosnące, punkty na osiach są zawsze siodłami, a współpraca wynosi populacje ponad pojemności $K_1, K_2$ — lecz bez nasycenia grozi wybuchem.

**[KLIK]**

*[wskazać dolną ramkę]* Trzy główne wnioski do zapamiętania:
1. W **konkurencji** koegzystencja wymaga $a_{12}, a_{21} < 1$, inaczej działa zasada wykluczania Gausego.
2. W **symbiozie** umiarkowana współpraca ($b_{12}b_{21}K_1K_2 < 1$) podnosi oba gatunki ponad ich samotne pojemności.
3. Krytyka modelu jest kluczowa: liniowe korzyści powodują niefizyczny wybuch, a nasycenie Hollinga II przywraca realizm biologiczny.

---

### Slajd 21 — Bibliografia *(~0:15)*

Na ostatnim slajdzie zebraliśmy wykorzystaną literaturę — od podręczników Foryś oraz Allmana i Rhodesa, przez klasyczną książkę Gausego, po nowsze prace o symbiozie. Bardzo dziękujemy za uwagę i zapraszamy do pytań.

---

## 2. Odpowiedzi na potencjalne pytania z sali / od prowadzącego

### Pytanie 1 (Slajd 7): „Skąd wiadomo, że w konkurencji (i symbiozie) nie ma oscylacji — przecież samo $\operatorname{tr} < 0$ i $\det > 0$ dopuszcza stabilne ognisko (spirale)?”
**Jak odpowiedzieć:** Sprawdzamy wyróżnik równania charakterystycznego $\Delta = (\operatorname{tr} J)^2 - 4\det J$. W punkcie $(\bar{x}_1, \bar{x}_2)$ konkurencji mamy $\operatorname{tr} J = -(r_1\bar{x}_1 + r_2\bar{x}_2)$ oraz $\det J = r_1 r_2 \bar{x}_1 \bar{x}_2(1 - a_{12}a_{21})$, więc:
$$\Delta = (r_1\bar{x}_1 + r_2\bar{x}_2)^2 - 4 r_1 r_2 \bar{x}_1 \bar{x}_2(1 - a_{12}a_{21}) = (r_1\bar{x}_1 - r_2\bar{x}_2)^2 + 4 r_1 r_2 a_{12} a_{21} \bar{x}_1 \bar{x}_2 > 0.$$
Ponieważ $\Delta > 0$, obie wartości własne są zawsze rzeczywiste — układ nigdy nie wpada w oscylacje. Analogiczny rachunek daje $\Delta > 0$ również w symbiozie.

### Pytanie 2 (Slajdy 16–17): „W dowodzie wyszło $\bar{t} = \frac{1}{\gamma N_0} \approx 3{,}33$. Czemu na wykresie populacja wybucha już w $t^* \approx 1{,}47$?”
**Jak odpowiedzieć:** Wartość $\bar{t} \approx 3{,}33$ to tylko **górne oszacowanie**, bo w dowodzie odrzuciliśmy dodatni człon liniowy $+rN$ (biorąc $\dot{N} > \gamma N^2$). Dokładne rozwiązanie równania Bernoulliego $\dot{N} = rN + \gamma N^2$ daje:
$$t^* = \frac{1}{r}\ln\!\left(1 + \frac{r}{\gamma N_0}\right) = \ln\!\left(1 + \frac{1}{0{,}3}\right) = \ln\!\left(\frac{13}{3}\right) \approx 1{,}466 < 3{,}33,$$
co zgadza się z asymptotą na wykresie.

### Pytanie 3 (Slajd 16): „Co się dzieje na granicy $b_{12}b_{21}K_1K_2 = 1$, gdy parametry NIE są symetryczne?”
**Jak odpowiedzieć:** Równość ta oznacza $\frac{1}{b_{12}K_1} = b_{21}K_2$, więc izokliny są równoległe i tworzą nieskończony pas. Trajektorie wchodzą w ten pas, gdzie $N_2 \approx b_{21}K_2 N_1 + \text{const}$, co znosi człony kwadratowe — populacje rosną do nieskończoności, ale **bez wybuchu w skończonym czasie** (co najwyżej wykładniczo).

### Pytanie 4 (Slajd 12): „Jak zmienia się portret fazowy w mutualizmie obligatoryjnym?”
**Jak odpowiedzieć:** Punkt $(0, 0)$ staje się **stabilny**, a na osiach znikają punkty $(K_1, 0)$ i $(0, K_2)$. W pierwszej ćwiartce pojawia się próg (siodło z separatrysą): poniżej progu oba gatunki **wymierają** (efekt Allee), dopiero powyżej progu zaczynają wspólnie rosnąć.

### Pytanie 5 (Slajd 18): „Co oznaczają kropkowane linie na poziomie $6$ w Hollingu II i skąd pewność, że izokliny zawsze się przetną?”
**Jak odpowiedzieć:** Gdy $N_2 \to \infty$, korzyść $\frac{b_{12}N_2}{1 + c_{12}N_2} \to \frac{b_{12}}{c_{12}} = \frac{0{,}8}{0{,}4} = 2$. Izoklina $\dot{N}_1 = 0$ ma więc pionową asymptotę $N_1 = K_1(1 + b_{12}/c_{12}) = 6$, a $\dot{N}_2 = 0$ poziomą asymptotę $N_2 = 6$. Skoro czerwona startuje z $(2, 0)$ i nie przekracza $N_1 = 6$, a niebieska startuje z $(0, 2)$ i nie przekracza $N_2 = 6$, z ciągłości muszą się przeciąć w kwadracie $[0, 6]^2$ dla **dowolnie dużych** $b_{ij} > 0$.

### Pytanie 6: „Dlaczego w skryptach Pythona użyliście metody Eulera, a nie np. `scipy.integrate.solve_ivp`?”
**Jak odpowiedzieć:** Świadomie zachowaliśmy prosty, przejrzysty schemat Eulera w przód (z małym krokiem $\Delta t = 0{,}01$ dla konkurencji i $\Delta t = 0{,}0005$ przy wybuchu symbiozy), zgodny ze stylem skryptów z zajęć (Python + NumPy + Matplotlib, bez dodatkowych bibliotek).
