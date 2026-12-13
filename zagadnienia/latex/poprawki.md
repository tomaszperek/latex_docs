# Poprawki merytoryczne — opracowanie zagadnień na egzamin licencjacki

Data weryfikacji: 2026-12-13. Zakres: `sections/001`–`166`.

## Podsumowanie

- **Objętość:** wszystkie 166 zagadnień mieszczą się na jednej stronie A4. Sprawdzone kompilacją: zagadnienia zajmują kolejne strony od 5 do 170, a bibliografia stronę 171. Propozycje uzupełnień podają, co skrócić w zamian.
- **Zgodność z pytaniami:** treść w trzecim argumencie `\zagadnienie` zgadza się z oficjalną listą pytań we wszystkich 166 plikach.
- **Rachunki:** przykłady liczbowe i współrzędne rysunków TikZ przeliczono ponownie.
- **Błędy merytoryczne (fałszywe tezy):** nie znaleziono.
- **Uwagi:** 25 w 22 plikach. Luki w dowodach: 4 (105, 116, 145, 148). Uzupełnienia treści: 5 (079, 115, 132, 156, 165). Drobne: 16.

Priorytet poprawek:
1. **Luki:** 148 (błędne koło przy $\PP(\emptyset)=0$), 105 (dowód twierdzenia Sylvestera), 116 (prawo skracania tylko w jedną stronę), 145 (wniosek globalny z twierdzenia lokalnego).
2. **Uzupełnienia:** 079, 115, 132, 156, 165.
3. **Drobne:** pozostałe uwagi.

Uwagi techniczne (nie merytoryczne):
- 17 ostrzeżeń `Overfull \hbox`, w tym 55–64 pt w 037 i 057. Sprawdzić wizualnie, czy tekst nie wychodzi za margines.
- W tekście przyjęto $\N=\{0,1,2,\dots\}$ (003, 006, 008, 009). Wszędzie, gdzie występuje $1/n$ dla $n\in\N$, należy pisać $\N_+$ (zob. 130–132).

---

## Zagadnienia 001–031

### 027 — Granica funkcji w punkcie i granice jednostronne

- **[waga: drobne]** `sections/027-granica-funkcji-granice-jednostronne.tex:4` — Definicja granicy wprowadza pojęcie punktu skupienia, ale nigdzie nie zakłada, że $x_0$ **jest** punktem skupienia $D$. Bez tego założenia warunki Cauchy'ego i Heinego są spełnione w sposób pusty dla punktu izolowanego (lub odległego od $D$) przy **dowolnym** $g$, więc granica nie byłaby jednoznaczna. Definicje jednostronne (w. 21, 25) mają to założenie wprost, a definicja główna nie. **Propozycja:** w w. 4 zamienić „Liczbę $g \in \R$ nazywamy…” na „Niech $x_0$ będzie punktem skupienia zbioru $D$. Liczbę $g \in \R$ nazywamy…” (kilka słów, bez wpływu na objętość strony).

### Uwagi sprawdzone i odrzucone (nie wymagają zmian)

Dla przejrzystości: te miejsca sprawdziłem i świadomie nie zgłaszam ich jako uwag.
- 015, w. 65–75: oś liczbowa z $q_n$ i $\varphi$ nie zachowuje skali, ale kolejność $q_1<q_3<\varphi<q_4<q_2$ jest poprawna, a komentarz w kodzie mówi, że to celowe.
- 020, wniosek (4): przejście „ciąg Cauchy'ego z podciągiem zbieżnym ⇒ cały ciąg zbieżny” jest tylko zasygnalizowane, ale pełny argument jest w 023 (zarys, krok 3).
- 022, rysunek: linia $n_0$ ma rolę tylko ilustracyjną (dla $k<3$ punkty $b_k$ też leżą między $a_k$ i $c_k$). To nie jest błąd.
- 029, rysunek Darboux: krzywa przecina prostą $y=y_0$ trzy razy, a $c$ zaznaczono w jednym z tych punktów. To jest zgodne z twierdzeniem (istnienie, nie jednoznaczność).

Bez uwag: 001, 002, 003, 004, 005, 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016, 017, 018, 019, 020, 021, 022, 023, 024, 025, 026, 028, 029, 030, 031.

---

## Zagadnienia 032–064

### 037 — Funkcje wykładnicze, trygonometryczne i odwrotne do nich

- **[waga: drobne]** `sections/037-funkcje-elementarne.tex:6-66` — pytanie wprost wymaga „wykresów”. Rysunek pokazuje tylko pary $e^x/\ln x$, $\sin/\arcsin$ i $\tg/\arctg$. Brakuje $\cos/\arccos$ oraz $\ctg/\arcctg$, które w tekście są omówione tylko słownie. **Propozycja:** ponieważ strona jest pełna, zamiast dodawać panele wystarczy jedno zdanie pod rysunkiem: „Wykresy $\cos$ i $\arccos$ otrzymujemy z $\sin$, $\arcsin$ przez $\cos x=\sin(x+\tfrac{\pi}{2})$, $\arccos y=\tfrac{\pi}{2}-\arcsin y$; analogicznie $\ctg x=-\tg(x-\tfrac{\pi}{2})$, $\arcctg y=\tfrac{\pi}{2}-\arctg y$.” Dzięki temu student umie te wykresy odtworzyć na egzaminie.

### 039 — Ciąg funkcyjny, zbieżność punktowa i jednostajna

- **[waga: drobne]** `sections/039-ciag-funkcyjny-zbieznosc.tex:14` — napisano „norma supremum na przestrzeni funkcji ograniczonych”, ale ten warunek stosuje się do $f_n-f$, które nie musi być ograniczone (np. $f_n=f+1/n$ dla nieograniczonej $f$). Sam warunek $\sup_D|f_n-f|\to0$ jest poprawny, bo dopuszcza wartość $+\infty$ dla skończenie wielu $n$; nieścisły jest tylko komentarz w nawiasie. **Propozycja:** `(supremum może być równe $+\infty$; dla funkcji ograniczonych jest to norma)`.

### 054 — Ekstrema funkcji wielu zmiennych

- **[waga: drobne]** `sections/054-ekstrema-funkcji-wielu-zmiennych.tex:23` — sformułowanie „choć wszędzie $H = 0$” jest mylące. Hesjan $x^4+y^4$ to $\operatorname{diag}(12x^2,12y^2)$, czyli znika tylko w $(0,0)$, a nie wszędzie. Analogicznie jest dla $-x^4-y^4$ i $x^3+y^3$. Chodzi o to, że w badanym punkcie krytycznym $\det H_f(0,0)=0$ (macierz jest wręcz zerowa), więc kryterium Sylvestra nic nie rozstrzyga. **Propozycja:** `\dots a $x^3+y^3$ nie ma ekstremum, choć we wszystkich trzech przypadkach $H_f(0,0)=0$).`

Bez uwag: 032, 033, 034, 035, 036, 038, 040, 041, 042, 043, 044, 045, 046, 047, 048, 049, 050, 051, 052, 053, 055, 056, 057, 058, 059, 060, 061, 062, 063, 064.

---

## Zagadnienia 065–095

### 067 — Argument i postać trygonometryczna liczby zespolonej
- **[waga: drobne]** `sections/067-argument-postac-trygonometryczna.tex:56-81` — Rysunek TikZ jest w środowisku `przyklad` z konkretnymi liczbami $z_1=1+i\sqrt3$ ($\arg=60^\circ$) i $z_2=-1+i$ ($\arg=135^\circ$), ale pokazuje kąty $\varphi_1=25^\circ$, $\varphi_2=50^\circ$ i podpisuje wektory jako $z_1$, $z_2$. Czytelnik może uznać, że to rysunek tych liczb, a się nie zgadza. **Propozycja:** dodać podpis, np. `\node[font=\scriptsize]{(schemat ogólny: $\arg(z_1z_2)=\varphi_1+\varphi_2$)}`, albo przerysować dla prawdziwych kątów $60^\circ$ i $135^\circ$ (wtedy iloczyn ma argument $195^\circ\equiv-165^\circ$, zgodnie z $\operatorname{Arg}(z_1z_2)=-11\pi/12$ w tekście).

### 075 — Równania Cauchy'ego--Riemanna i różniczkowalność zespolona
- **[waga: drobne]** `sections/075-rownania-cauchyego-riemanna.tex:41` — Zdanie, że C–R w punkcie „nie gwarantuje różniczkowalności w $\R^2$ ani nawet ciągłości”, nie ma przykładu na drugą część: obie podane funkcje ($\sqrt{|xy|}$ i $z^5/|z|^4$) są ciągłe w $0$. **Propozycja:** albo usunąć „ani nawet ciągłości”, albo dopisać jeden klasyczny przykład: $f(z)=e^{-z^{-4}}$, $f(0)=0$ — spełnia C–R w $0$ (na osiach $f(t)=f(it)=e^{-t^{-4}}$, więc pochodne cząstkowe w $0$ są zerowe), ale nie jest ciągła w $0$ ($f(re^{i\pi/4})=e^{r^{-4}}\to\infty$).

### 079 — Twierdzenie Cauchy'ego o całce po krzywej zamkniętej
- **[waga: uzupełnienie]** `sections/079-twierdzenie-cauchyego-calka.tex:9-11` — Twierdzenie Cauchy'ego dla obszaru jednospójnego/gwiaździstego jest sformułowane, ale udowodniony (szkicowo) jest tylko lemat Goursata dla trójkąta. Brakuje przejścia od trójkąta do dowolnej krzywej zamkniętej, a to sedno pytania. Przypadek ogólnie jednospójny można zostawić bez dowodu. **Propozycja:** dopisać jedno zdanie: „Jeśli $U$ jest gwiaździsty względem $a$, kładziemy $F(z):=\int_{[a,z]}f$; z Goursata (dla trójkąta $a,z,z+h$) $F(z+h)-F(z)=\int_{[z,z+h]}f$, skąd z ciągłości $f$ mamy $F'=f$ w $U$. Zatem $\int_\gamma f=F(\gamma(b))-F(\gamma(a))=0$ dla każdej zamkniętej $\gamma\subs U$.” Miejsce: skrócić drugie zdanie uwagi w l. 66 (o tym, że Goursat nie wymaga ciągłości $f'$) albo wstęp o oszacowaniu ML.

Bez uwag: 065, 066, 068, 069, 070, 071, 072, 073, 074, 076, 077, 078, 080, 081, 082, 083, 084, 085, 086, 087, 088, 089, 090, 091, 092, 093, 094, 095.

---

## Zagadnienia 096–125

### 101 — Wyznacznik Grama i jego własności
- **[waga: drobne]** `sections/101-wyznacznik-grama.tex:25-29` — twierdzenie o odległości wektora od podprzestrzeni, $\dist(v,W)=\sqrt{\Gamma(v_1,\dots,v_k,v)/\Gamma(v_1,\dots,v_k)}$, jest podane bez żadnego uzasadnienia, choć wynika w jednej linii z własności (1)–(2) udowodnionych wyżej. Na egzaminie łatwo o pytanie „skąd ten wzór?”. **Propozycja:** dopisać pod wzorem jedno zdanie, a dla zachowania jednej strony skrócić Fakt o objętości (np. usunąć nawias z rekurencją „podstawa × wysokość”, która jest tym samym rachunkiem):
  ```latex
  (Istotnie: $v-P(v)=v-\sum c_iv_i$, więc z (1) $\Gamma(v_1,\dots,v_k,v)=\Gamma(v_1,\dots,v_k,v-Pv)$, a ponieważ $v-Pv\perp W$, macierz Grama jest blokowo-diagonalna: $\Gamma(v_1,\dots,v_k,v)=\Gamma(v_1,\dots,v_k)\,\norm{v-Pv}^2$.)
  ```

### 103 — Izometrie liniowe
- **[waga: drobne]** `sections/103-izometrie-liniowe.tex:71` — „z ortogonalności wektorów własnych dla $e^{\pm i\varphi}$” to fakt dla macierzy unitarnych/normalnych, który nigdzie wcześniej nie pada. Wyrażenie $\inner{z}{\bar z}$ we wzorze to w rzeczywistości $z^Tz=\sum z_k^2$, a dla tej wielkości można podać bezpośrednie uzasadnienie w jednej linii, bez odwoływania się do teorii operatorów unitarnych. **Propozycja:** zastąpić fragment „z ortogonalności wektorów własnych dla $e^{\pm i\varphi}$ mamy” tekstem (długość bez zmian):
  ```latex
  ponieważ $z^Tz=(Qz)^T(Qz)=\lambda^2 z^Tz$ i $\lambda^2=e^{2i\varphi}\neq 1$, mamy
  ```

### 105 — Formy kwadratowe, twierdzenie Sylvestera
- **[waga: luka]** `sections/105-formy-kwadratowe-sylvester.tex:26` — w dowodzie (⇐) istnienie rozkładu $A=LDL^T$ z $d_1,\dots,d_{n-1}>0$ jest wywnioskowane z założenia indukcyjnego słowami „więc istnieje…”, ale to nie wynika wprost: założenie indukcyjne daje tylko dodatnią określoność $A_{n-1}$, a krok redukcji do $n$ trzeba wykonać. Na tym kroku opiera się cały dowód. **Propozycja:** zastąpić to zdanie poniższym (tej samej długości; rachunek $P^TAP$ sprawdzony):
  ```latex
  Dla $n\ge2$ zapiszmy $A=\begin{pmatrix}A_{n-1}&b\\ b^T&c\end{pmatrix}$. Z założenia indukcyjnego $A_{n-1}$ jest dodatnio określona (więc odwracalna). Dla $P=\begin{pmatrix}I&-A_{n-1}^{-1}b\\0&1\end{pmatrix}$ ($\det P=1$) mamy $P^TAP=\diag(A_{n-1},d)$, $d=c-b^TA_{n-1}^{-1}b$. Stąd $\Delta_n=\Delta_{n-1}d$, więc $d=\Delta_n/\Delta_{n-1}>0$ i $Q(Py)=y'^TA_{n-1}y'+d\,y_n^2>0$ dla $y\neq0$.
  ```

### 115 — Grupy permutacji, transpozycje i parzystość
- **[waga: uzupełnienie]** `sections/115-grupy-permutacji-parzystosc.tex:23-30` — twierdzenie o znaku permutacji (że $\sigma\cdot\Delta=\pm\Delta$, że $\sgn$ jest homomorfizmem, że $\sgn(\tau)=-1$ i że $\sgn=(-1)^{I(\sigma)}$) jest podane bez dowodu. A to właśnie ono uzasadnia, że pojęcie parzystości jest dobrze określone, czyli jest sednem pytania o parzystość. Przykład jest poprawny: $\sigma=[3,4,2,1]=(1\,3\,2\,4)=(1\,4)(1\,2)(1\,3)$, $I(\sigma)=5$, diagram strzałkowy też się zgadza. **Propozycja:** dopisać po twierdzeniu krótki szkic. Żeby zmieścić się na stronie, usunąć zdanie o tw. Cayleya (l. 44) oraz nawias „(lub złożenie $0$ transpozycji)” (l. 20).
  ```latex
  \begin{zarys}
  Dla $i<j$ czynnik $x_{\sigma(i)}-x_{\sigma(j)}$ jest $\pm$ czynnikiem $\Delta$, każdy czynnik $\Delta$ pojawia się dokładnie raz, a znak $-$ występuje dokładnie dla inwersji; stąd $\sigma\cdot\Delta=(-1)^{I(\sigma)}\Delta$, czyli (3). Ponieważ $(\sigma\tau)\cdot\Delta=\sigma\cdot(\tau\cdot\Delta)$, $\sgn$ jest homomorfizmem; transpozycja $(a\,b)$, $a<b$, ma $2(b-a)-1$ inwersji, więc $\sgn(a\,b)=-1$. (2) wynika z (1).
  \end{zarys}
  ```

### 116 — Pierścień, dzielniki zera i dziedzina całkowitości
- **[waga: luka]** `sections/116-pierscien-dzielniki-zera-dziedzina.tex:33` — fakt jest sformułowany jako równoważność („wtedy i tylko wtedy”), ale uzasadnienie pokazuje tylko jedną implikację: brak dzielników zera ⇒ prawo skracania. W rozumowaniu „…przy braku dzielników zera… jest to równoważne $b-c=0$” brak dzielników zera jest założony. Implikacja odwrotna nie jest wykazana. **Propozycja:** dopisać na końcu l. 33:
  ```latex
  Odwrotnie, jeśli zachodzi prawo skracania, $ab=0$ i $a\neq0$, to $ab=a\cdot 0$, skąd $b=0$.
  ```

Bez uwag: 096, 097, 098, 099, 100, 102, 104, 106, 107, 108, 109, 110, 111, 112, 113, 114, 117, 118, 119, 120, 121, 122, 123, 124, 125.

---

## Zagadnienia 126–146

### 129 — Homeomorfizm
- **[waga: drobne]** `sections/129-homeomorfizm.tex:26-41` vs `:76` — rysunek (a) to rzut z bieguna $N=(0,2)$ okręgu o środku $(0,1)$ na prostą styczną $y=0$ w biegunie południowym. Wzór $h(x,y)=\frac{x}{1-y}$ z linii 76 opisuje natomiast rzut z $N=(0,1)$ okręgu jednostkowego $S^1$ na prostą równikową. Oba odwzorowania są homeomorfizmami $S^1\setminus\{N\}\to\R$, ale rysunek nie ilustruje podanego wzoru: współrzędne różnią się czynnikiem 2 i przesunięciem okręgu. **Propozycja:** albo przesunąć rysunek (okrąg o środku $(0,0)$, promień 1, prosta $y=0$ przez środek), albo dopisać w podpisie: `rzut z bieguna na prostą styczną (odwzorowanie $2h$ po przesunięciu okręgu)`.

### 130 — Otoczenie, baza otoczeń w przestrzeni metrycznej
- **[waga: drobne]** `sections/130-otoczenie-baza-metryczna.tex:26`, `:76` — kule $B(x_0,1/n)$, $n\in\N$. Jeżeli w makrach $\N$ zawiera $0$, to wyraz $1/0$ nie ma sensu. W innych plikach (np. 126) jest $\N_+$. **Propozycja:** `$n \in \N_+$`.

### 131 — Przestrzeń ośrodkowa
- **[waga: drobne]** `sections/131-przestrzen-osrodkowa.tex:16`, `:21` — ten sam problem: $B(a,1/n)$ i „$1/n$-sieć” przy $n\in\N$. **Propozycja:** `$n \in \N_+$`.

### 132 — Pokrycie, zwartość
- **[waga: drobne]** `sections/132-pokrycie-zwartosc.tex:63` — $K=\{0\}\cup\{1/n : n\in\N\}$. **Propozycja:** `\{1/n : n \in \N_+\}`.
- **[waga: uzupełnienie]** `sections/132-pokrycie-zwartosc.tex:11-19` — twierdzenie o równoważności warunków zwartości (pokryciowa, ciągowa, …) podaje same równoważności, bez żadnego uzasadnienia. Na egzaminie warto mieć przynajmniej szkic jednej implikacji. Żeby zmieścić się na stronie, można usunąć punkt (4) o rodzinach scentrowanych. **Propozycja (w miejsce p. (4)):**
  ```latex
  \textit{Szkic (1)$\Rightarrow$(2):} gdyby $(x_n)$ nie miał podciągu zbieżnego,
  to każdy $x \in X$ miałby kulę $B(x,r_x)$ zawierającą $x_n$ tylko dla skończenie
  wielu $n$; skończone podpokrycie $\{B(x_i,r_{x_i})\}_{i\mlr k}$ zawierałoby wtedy
  tylko skończenie wiele wyrazów ciągu --- sprzeczność.
  ```

### 137 — RRZ $n$-tego rzędu, zagadnienie Cauchy'ego
- **[waga: drobne]** `sections/137-rrz-n-tego-rzedu-cauchy.tex:16` — definicja rozwiązania osobliwego jako takiego, którego „nie można uzyskać z rodziny ogólnej dla żadnego doboru stałych”, jest nieprecyzyjna. Tę własność mają też rozwiązania sklejane z kawałków różnych krzywych rodziny, a one nie są osobliwe. Standardowa definicja: rozwiązanie, w każdym punkcie którego naruszona jest jednoznaczność zagadnienia Cauchy'ego. **Propozycja:** `rozwiązanie, w każdym punkcie którego naruszona jest jednoznaczność rozwiązania zagadnienia Cauchy'ego (np.\ obwiednia rodziny rozwiązań)`.

### 139 — Równania o zmiennych rozdzielonych
- **[waga: drobne]** `sections/139-rownania-zmienne-rozdzielone.tex:15` — dowód pokazuje tylko, że każde rozwiązanie spełnia $G(y)=F(x)-F(x_0)+G(y_0)$, czyli jednoznaczność. Brakuje sprawdzenia, że funkcja $y=G^{-1}(\dots)$ rzeczywiście jest rozwiązaniem, czyli istnienia. **Propozycja:** dopisać `Odwrotnie: różniczkując $G(y(x)) = F(x)-F(x_0)+G(y_0)$ dostajemy $y'/g(y) = f(x)$, więc $y$ jest rozwiązaniem.`

### 145 — Warunek Lipschitza i tw. Picarda–Lindelöfa
- **[waga: luka]** `sections/145-warunek-lipschitza-picard.tex:41` — przykład 3 wnioskuje, że dla $y'=p(x)y+q(x)$ rozwiązanie istnieje na całym $I$. Podane twierdzenie (linie 15–24) jest jednak lokalne i dotyczy prostokąta. Na pasie $[c,d]\times\R$ mamy $M=\infty$, więc $h=\min(a,b/M)$ nie daje całego $[c,d]$. Wniosek wymaga wersji twierdzenia dla pasa. **Propozycja:** zamienić końcówkę na:
  ```latex
  ... ze stałą $\sup_{[c,d]}\abs{p}$. W wersji „pasowej” tw.\ Picarda ($f$ ciągła na
  $[c,d]\times\R$, globalnie lipschitzowska względem $y$) operator $T$ działa na całym
  $C([c,d])$ i jest zwężający w normie Bielickiego, więc rozwiązanie istnieje na całym $[c,d]$,
  a zatem na całym $I$.
  ```
  Długość zmienia się nieznacznie, więc strona powinna się zmieścić. W razie potrzeby można skrócić Uwagę o tw. Peano do jednego zdania.

Bez uwag: 126, 127, 128, 133, 134, 135, 136, 138, 140, 141, 142, 143, 144, 146.

---

## Zagadnienia 147–166

### 148 — Własności prawdopodobieństwa

- **[waga: luka]** `sections/148-wlasnosci-prawdopodobienstwa.tex:23` — W dowodzie $\PP(\emptyset)=0$ jest argument „wobec $\PP(\emptyset)\in[0,1]$ musi być $\PP(\emptyset)=0$”. To błędne koło: ograniczenie $\PP\le 1$ dowodzi się dopiero w punkcie (2), który sam korzysta z (1). Z aksjomatów mamy tylko $\PP(\emptyset)\in[0,\infty)$. Wystarczy skończoność i nieujemność. **Propozycja:** zastąpić końcówkę zdania tekstem: „ponieważ $\PP(\emptyset)$ jest skończoną liczbą nieujemną, a szereg $\sum_{k=1}^{\infty}\PP(\emptyset)$ jest zbieżny (do $\PP(\emptyset)$), musi być $\PP(\emptyset)=0$”.

### 154 — Wartość oczekiwana

- **[waga: drobne]** `sections/154-wartosc-oczekiwana.tex:12` — Zbiór wartości zmiennej dyskretnej $I$ jest opisany jako „przeliczalny”, a może być też skończony (np. rozkład dwupunktowy). **Propozycja:** „$I$ co najwyżej przeliczalny”.

### 156 — Rozkład normalny, własności, zastosowanie

- **[waga: uzupełnienie]** `sections/156-rozklad-normalny.tex:69` — W pytaniu jest „zastosowanie”, ale brak przykładu liczbowego zastosowania: standaryzacji i odczytu z tablic $\Phi$. Na egzaminie takiego przykładu się oczekuje. **Propozycja:** skrócić punkt (4) uwagi („Nauki ścisłe i finanse”) do jednego zdania, a w zwolnione miejsce wstawić:
  `\emph{Przykład:} wzrost $X\sim N(175, 7^2)$ [cm]; $\PP(168\le X\le 189)=\Phi\bigl(\tfrac{189-175}{7}\bigr)-\Phi\bigl(\tfrac{168-175}{7}\bigr)=\Phi(2)-\Phi(-1)=\Phi(2)+\Phi(1)-1\approx 0{,}9772+0{,}8413-1=0{,}8185$.`

### 163 — Estymator nieobciążony i estymatory wariancji w $N(\mu,\sigma^2)$

- **[waga: drobne]** `sections/163-estymator-nieobciazony-wariancja-normalnego.tex:40` — Uwaga w nawiasie mówi, że dowód wymaga tylko „nieskorelowaności oraz wspólnej średniej i skończonej wariancji”. Potrzebna jest jednak **wspólna** wariancja $\sigma^2$: korzysta się z $\EE(X_i-\mu)^2=\sigma^2$ dla każdego $i$ oraz z $\Var\bar X=\sigma^2/n$. **Propozycja:** „…wykorzystuje jedynie nieskorelowaność oraz wspólną średnią $\mu$ i wspólną skończoną wariancję $\sigma^2$…”.

### 165 — Przedział ufności, przykłady

- **[waga: uzupełnienie]** `sections/165-przedzial-ufnosci.tex:37` — Wszystkie przykłady dotyczą modelu normalnego. Warto dodać jeden klasyczny przedział asymptotyczny (frakcja, z CTG), bo pokazuje metodę funkcji centralnej poza modelem $N(\mu,\sigma^2)$. **Propozycja:** dopisać punkt (4) w `enumerate`:
  `\item \textbf{Asymptotyczny dla frakcji $p$ (model $B(1,p)$, duże $n$):} z CTG i lematu Słuckiego $\frac{\hat p-p}{\sqrt{\hat p(1-\hat p)/n}}\xrightarrow{d}N(0,1)$, $\hat p=\bar X$, więc $p\in\bigl[\hat p-u_{1-\alpha/2}\sqrt{\hat p(1-\hat p)/n},\;\hat p+u_{1-\alpha/2}\sqrt{\hat p(1-\hat p)/n}\bigr]$ na poziomie $\approx 1-\alpha$.`
  Miejsce: skrócić Uwagę „Interpretacja częstościowa” (l. 12) do jednego zdania, bo prawy panel rysunku pokazuje to samo. Ewentualnie usunąć zdanie końcowe w (2) (l. 31) o szerokości przedziału.

Bez uwag: 147, 149, 150, 151, 152, 153, 155, 157, 158, 159, 160, 161, 162, 164, 166.

Weryfikacja obejmowała m.in.: wszystkie rachunki liczbowe, np. 150 (98/593), 151 (B(10;0,3)), 157 (2Φ(1,1)−1), 164 (MSE trzech estymatorów, w tym $(n-1)(n+1)c^2-2(n-1)c+1$ i nierówności dla $n\ge2$; wartości na wykresie dla $n=5$: 1/3; 0,36; 0,5), 165 ([9,216; 10,784] oraz $\varphi(1{,}96)=0{,}0584$). Sprawdzono też współrzędne TikZ, np. 163 (sieczna $\sqrt t$ i punkt 1,382) oraz 166: punkty mają sumę reszt równą 0 i $\sum(x_i-\bar x)e_i=0$, więc prosta $0{,}55+0{,}55x$ jest dokładną prostą MNK, a $\bar y=1{,}939$. Dodatkowo: numeracja odwołania „Uwaga 159.2” jest zgodna z licznikiem `tw`, a konwencja $\N=\{0,1,\dots\}$ w 162 (Poisson, $k\in\N$) jest zgodna z przyjętą w 008.

---
