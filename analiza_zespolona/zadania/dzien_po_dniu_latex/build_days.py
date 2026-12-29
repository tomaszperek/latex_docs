#!/usr/bin/env python3
"""
Składa 14 kompletnych plików dnia (generated/day01_full.tex .. day14_full.tex)
dla kompilacji `dzien_po_dniu.pdf`:
  1. Teoria (z wykładu)          [z days_content/dayXX.tex]
  2. Wzory do zapamiętania       [z days_content/dayXX.tex]
  3. Zadania na dziś             [ekstrahowane 1:1 ze zweryfikowanych .tex]
  4. Rozwiązania zadań           [ekstrahowane 1:1 ze zweryfikowanych .tex]
"""

import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC_LATEX = HERE.parent / "latex"
GEN_DIR = HERE / "generated"
GEN_DIR.mkdir(parents=True, exist_ok=True)


def extract_tasks(path: Path) -> dict[str, tuple[str, str]]:
    txt = path.read_text(encoding="utf-8")
    starts = list(re.finditer(r"\\begin\{zadbox\}\{([^}]+)\}", txt))
    out: dict[str, tuple[str, str]] = {}
    for idx, m in enumerate(starts):
        title = m.group(1).strip()
        end_z = txt.find(r"\end{zadbox}", m.end())
        stmt = txt[m.end():end_z].strip()
        sol_start = end_z + len(r"\end{zadbox}")
        sol_end = starts[idx + 1].start() if idx + 1 < len(starts) else txt.find(r"\end{document}", sol_start)
        sol = txt[sol_start:sol_end]
        sol = re.sub(r"\n%+\s*=+.*\Z", "", sol, flags=re.S)
        sol = re.sub(r"\n\\section\{[^}]*\}.*\Z", "", sol, flags=re.S)
        sol = re.sub(r"\n%+\s*---.*\Z", "", sol, flags=re.S)
        sol = sol.strip()
        assert sol.endswith(r"\end{odpbox}"), f"Malformed solution end in {title}"
        out[title] = (stmt, sol)
    return out


def slugify(key: str) -> str:
    return re.sub(r"[^a-zA-Z0-9]+", "_", key).strip("_").lower()


# Harmonogram 14 dni (100% zgodny z analiza_zespolona/plan_do_kolokwium.md)
# Każdy wpis: (nr_dnia, tytuł, tydzień_etykieta, zakres_krótki, etykieta_zadań, lista_kluczy_zadań)
PLAN = [
    (
        1,
        "Liczby zespolone, potęgowanie i pierwiastki",
        "Tydzień 1 --- Fundamenty",
        "Postać algebraiczna i trygonometryczna, wzór de Moivre'a, pierwiastki $n$-tego stopnia, równania w $\\C$",
        "1.1--1.5, D1.1--D1.3 (8 zadań)",
        ["Zadanie 1.1", "Zadanie 1.2", "Zadanie 1.3", "Zadanie 1.4", "Zadanie 1.5",
         "Zadanie D1.1", "Zadanie D1.2", "Zadanie D1.3"],
    ),
    (
        2,
        "Funkcje elementarne, logarytm, potęgi zespolone i konforemność",
        "Tydzień 1 --- Fundamenty",
        "$e^z$, $\\sin z, \\cos z$, $\\Log z$, funkcja Żukowskiego, potęga $z^w$, zasada konforemności",
        "D2.1--D2.3, D3.1 (4 zadania / 9 podpunktów)",
        ["Zadanie D2.1", "Zadanie D2.2", "Zadanie D2.3", "Zadanie D3.1"],
    ),
    (
        3,
        "Odwzorowania homograficzne (Möbiusa)",
        "Tydzień 1 --- Fundamenty",
        "Homografia, własność okręgowa, obrazy zbiorów, dwustosunek, przekształcenie Cayleya",
        "2.1--2.5, D3.2--D3.3 (7 zadań)",
        ["Zadanie 2.1", "Zadanie 2.2", "Zadanie 2.3", "Zadanie 2.4", "Zadanie 2.5",
         "Zadanie D3.2", "Zadanie D3.3"],
    ),
    (
        4,
        "Różniczkowalność zespolona i warunki Cauchy'ego--Riemanna",
        "Tydzień 1 --- Rachunek różniczkowy w C",
        "Pochodna zespolona, holomorficzność, równania Cauchy'ego--Riemanna, operatory Wirtingera",
        "3.1--3.5 (5 zadań)",
        ["Zadanie 3.1", "Zadanie 3.2", "Zadanie 3.3", "Zadanie 3.4", "Zadanie 3.5"],
    ),
    (
        5,
        "Funkcje harmoniczne i funkcja harmonicznie sprzężona",
        "Tydzień 1 --- Rachunek różniczkowy w C",
        "Równanie Laplace'a, harmoniczność $\\re f$ i $\\im f$, wyznaczanie funkcji sprzężonej",
        "4.1--4.4 (4 zadania)",
        ["Zadanie 4.1", "Zadanie 4.2", "Zadanie 4.3", "Zadanie 4.4"],
    ),
    (
        6,
        "Całka krzywoliniowa, oszacowanie Darboux i niezależność od drogi",
        "Tydzień 1 --- Całkowanie w C",
        "Parametryzacja, całka podstawowa, nierówność Darboux ($ML$), tw.\\ Cauchy'ego, funkcja pierwotna",
        "5.1--5.5, D4.1--D4.3 (8 zadań)",
        ["Zadanie 5.1", "Zadanie 5.2", "Zadanie 5.3", "Zadanie 5.4", "Zadanie 5.5",
         "Zadanie D4.1", "Zadanie D4.2", "Zadanie D4.3"],
    ),
    (
        7,
        "Próbne Kolokwium I i podsumowanie Tygodnia 1",
        "Tydzień 1 --- Sprawdzian wiedzy",
        "Powtórka Dni 1--6 + próbne kolokwium I na czas (ok.\\ 60 min)",
        "propI+II: Zad. 1--5 (5 zadań)",
        ["Zadanie 1 (3 p.)", "Zadanie 2 (4 p.)", "Zadanie 3 (4 p.)",
         "Zadanie 4 (5 p.)", "Zadanie 5 (4 p.)"],
    ),
    (
        8,
        "Wzór całkowy Cauchy'ego, szeregi potęgowe i Taylora",
        "Tydzień 2 --- Wzór Cauchy'ego i szeregi",
        "Uogólnione wzory Cauchy'ego, tw.\\ Weierstrassa, Cauchy--Hadamard, szereg Taylora, brzeg koła",
        "6.1--6.4, D5.1--D5.3 (7 zadań)",
        ["Zadanie 6.1", "Zadanie 6.2", "Zadanie 6.3", "Zadanie 6.4",
         "Zadanie D5.1", "Zadanie D5.2", "Zadanie D5.3"],
    ),
    (
        9,
        "Własności funkcji holomorficznych i start szeregów Laurenta",
        "Tydzień 2 --- Własności funkcji holomorficznych",
        "Wartość średnia, nierówności Cauchy'ego, Liouville, zasada maksimum, identyczność, Laurent ($z_0=0$)",
        "D6.1--D6.3, 7.1--7.2 (5 zadań)",
        ["Zadanie D6.1", "Zadanie D6.2", "Zadanie D6.3", "Zadanie 7.1", "Zadanie 7.2"],
    ),
    (
        10,
        "Szeregi Laurenta (\\texorpdfstring{$z_0 \\neq 0$}{z0 != 0}), punkty osobliwe i residua w \\texorpdfstring{$\\C$}{C}",
        "Tydzień 2 --- Osobliwości i residua",
        "Laurent wokół $z_0 \\neq 0$, klasyfikacja osobliwości, Sochocki, zera a bieguny, wzory na residua",
        "7.3--7.4, 8.1--8.4, D7.1 (7 zadań)",
        ["Zadanie 7.3", "Zadanie 7.4",
         "Zadanie 8.1", "Zadanie 8.2", "Zadanie 8.3", "Zadanie 8.4",
         "Zadanie D7.1"],
    ),
    (
        11,
        "Residuum w nieskończoności i całki niewłaściwe funkcji wymiernych",
        "Tydzień 2 --- Zastosowania residuów",
        "$\\Res_\\infty f$, tw.\\ o sumie residuów na $\\Cinf$, kontur półkolisty, całki niewłaściwe",
        "D7.2--D7.3, 9.1--9.4 (6 zadań)",
        ["Zadanie D7.2", "Zadanie D7.3",
         "Zadanie 9.1", "Zadanie 9.2", "Zadanie 9.3", "Zadanie 9.4"],
    ),
    (
        12,
        "Całki trygonometryczne, lemat Jordana i kontur wcięty",
        "Tydzień 2 --- Zaawansowane całki konturowe",
        "Podstawienie $z=e^{i\\theta}$, lemat Jordana (całki Fouriera), lemat o małym łuku (całka Dirichleta)",
        "D8.1--D8.3 (3 rozbudowane zadania)",
        ["Zadanie D8.1", "Zadanie D8.2", "Zadanie D8.3"],
    ),
    (
        13,
        "Lokalizacja zer (Rouché, zasada argumentu) i Próbne Kolokwium II",
        "Tydzień 2 --- Lokalizacja zer i sprawdzian",
        "Zasada argumentu, tw.\\ Rouchégo + próbne kolokwium II na czas (ok.\\ 60 min)",
        "D9.1--D9.3 + propI+II: Zad. 6--9 (7 zadań)",
        ["Zadanie D9.1", "Zadanie D9.2", "Zadanie D9.3",
         "Zadanie 6 (5 p.)", "Zadanie 7 (5 p.)", "Zadanie 8 (5 p.)", "Zadanie 9 (5 p.)"],
    ),
    (
        14,
        "Finałowa powtórka i pełna symulacja egzaminu",
        "Tydzień 2 --- Finał",
        "Mapa powiązań działów, lista pułapek, kompendium wzorów + pełny arkusz propI+II (Zad. 1--9)",
        "Symulacja propI+II (90 min) + czerwona lista",
        [],  # Dzień 14 zawiera arkusz symulacyjny propI+II z linkami do rozwiązań w Dniu 7 i Dniu 13
    ),
]


def main() -> None:
    all_tasks: dict[str, tuple[str, str]] = {}
    for fn in ["propI+II-rozwiazania.tex", "zdania_rozw.tex", "zadania_dodatkowe_rozw.tex"]:
        d = extract_tasks(SRC_LATEX / fn)
        for k, v in d.items():
            assert k not in all_tasks, f"Duplicate task key: {k}"
            all_tasks[k] = v

    assert len(all_tasks) == 76, f"Expected 76 total tasks, got {len(all_tasks)}"

    used_keys: list[str] = []
    prop_keys = [
        "Zadanie 1 (3 p.)", "Zadanie 2 (4 p.)", "Zadanie 3 (4 p.)",
        "Zadanie 4 (5 p.)", "Zadanie 5 (4 p.)", "Zadanie 6 (5 p.)",
        "Zadanie 7 (5 p.)", "Zadanie 8 (5 p.)", "Zadanie 9 (5 p.)",
    ]

    for day_num, title, week_tag, scope, task_label, keys in PLAN:
        lines: list[str] = []
        lines.append(f"% === AUTOMATYCZNIE WYGENEROWANY PLIK: DZIEŃ {day_num} ===")
        lines.append(f"\\dzienBaner{{{day_num}}}{{{title}}}{{{scope}}}{{{task_label}}}{{{week_tag}}}\n")
        lines.append(f"\\input{{days_content/day{day_num:02d}}}\n")

        if day_num < 14:
            lines.append("\\subsection{Zadania na dziś}\n")
            if day_num == 7:
                lines.append(
                    "\\noindent\\textit{Spróbuj rozwiązać poniższe 5 zadań z zestawu \\texttt{propI+II.pdf} "
                    "samodzielnie na czas (ok.\\ 60 minut), bez zaglądania do rozwiązań. "
                    "Po upływie czasu sprawdź dokładnie każdy krok na kolejnych stronach.}\n"
                )
            elif day_num == 13:
                lines.append(
                    "\\noindent\\textit{Najpierw rozwiąż trzy zadania z lokalizacji zer (\\texttt{D9.1--D9.3}), "
                    "a następnie zrób na czas (ok.\\ 60 minut) drugą część zestawu \\texttt{propI+II.pdf} (Zadania 6--9).}\n"
                )

            for key in keys:
                used_keys.append(key)
                stmt, _ = all_tasks[key]
                sl = slugify(key)
                display_title = f"propI+II --- {key}" if "(3 p.)" in key or "(4 p.)" in key or "(5 p.)" in key else key
                lines.append(f"\\phantomsection\\label{{zad:{sl}}}")
                lines.append(
                    f"\\begin{{zadbox}}{{{display_title} \\hfill "
                    f"{{\\scriptsize\\normalfont\\hyperref[sol:{sl}]{{\\color{{white!90}}Rozwiązanie $\\to$}}}}}}"
                )
                lines.append(stmt)
                lines.append("\\end{zadbox}\n")

            lines.append("\\clearpage")
            lines.append("\\subsection{Rozwiązania zadań}\n")
            for key in keys:
                _, sol = all_tasks[key]
                sl = slugify(key)
                display_title = f"propI+II --- {key}" if "(3 p.)" in key or "(4 p.)" in key or "(5 p.)" in key else key
                lines.append(f"\\rozwNaglowek{{sol:{sl}}}{{{display_title}}}{{zad:{sl}}}")
                lines.append(sol)
                lines.append("")
        else:
            # Dzień 14: pełny arkusz symulacyjny propI+II (Zad. 1-9) z klikalnymi odsyłaczami do rozwiązań w Dniu 7 i Dniu 13
            lines.append("\\subsection{Arkusz symulacyjny: pełny zestaw \\texorpdfstring{\\normalfont\\texttt{propI+II}}{propI+II} (90 min)}\n")
            lines.append(
                "\\noindent\\textit{Rozwiąż poniższe 9 zadań z zestawu \\texttt{propI+II.pdf} jednym ciągiem "
                "(limit: 90 minut, bez zaglądania do notatek). Kliknięcie linku w nagłówku każdej ramki "
                "przenosi bezpośrednio do pełnego rozwiązania z Dnia~7 (Zad.~1--5) lub Dnia~13 (Zad.~6--9).}\n"
            )
            for idx_p, key in enumerate(prop_keys, 1):
                stmt, _ = all_tasks[key]
                sl = slugify(key)
                day_ref = 7 if idx_p <= 5 else 13
                lines.append(
                    f"\\begin{{zadbox}}{{Symulacja --- {key} \\hfill "
                    f"{{\\scriptsize\\normalfont\\hyperref[sol:{sl}]{{\\color{{white!90}}Rozwiązanie (Dzień {day_ref}) $\\to$}}}}}}"
                )
                lines.append(stmt)
                lines.append("\\end{zadbox}\n")

            lines.append("\\clearpage")
            lines.append("\\subsection{Odsyłacze do rozwiązań i lista kontrolna przed egzaminem}\n")
            lines.append(
                "\\begin{tipbox}[Szybki dostęp do rozwiązań arkusza symulacyjnego]\n"
                "Pełne rozwiązania krok po kroku zadań z arkusza symulacyjnego znajdują się w:\n"
                "\\begin{itemize}\n"
                "  \\item \\textbf{Dzień 7 (Próbne Kolokwium I):} "
                + ", ".join(f"\\hyperref[sol:{slugify(k)}]{{Zad.~{i}}}" for i, k in enumerate(prop_keys[:5], 1))
                + ";\n"
                "  \\item \\textbf{Dzień 13 (Próbne Kolokwium II):} "
                + ", ".join(f"\\hyperref[sol:{slugify(k)}]{{Zad.~{i}}}" for i, k in enumerate(prop_keys[5:], 6))
                + ".\n"
                "\\end{itemize}\n"
                "\\end{tipbox}\n"
            )
            lines.append(
                "\\begin{wykbox}{Indeks szybkiej powtórki --- wszystkie 14 dni}\n"
                "Jeśli podczas symulacji któreś zadanie sprawiło trudność, wróć bezpośrednio do odpowiedniego dnia:\n"
                "\\begin{itemize}\n"
                "  \\item Potęgowanie i pierwiastki $\\to$ \\hyperref[dzien:1]{Dzień 1}; "
                "Logarytm, potęgi $z^w$, konforemność $\\to$ \\hyperref[dzien:2]{Dzień 2};\n"
                "  \\item Homografie $\\to$ \\hyperref[dzien:3]{Dzień 3}; "
                "Równania Cauchy'ego--Riemanna $\\to$ \\hyperref[dzien:4]{Dzień 4}; "
                "Funkcje harmoniczne $\\to$ \\hyperref[dzien:5]{Dzień 5};\n"
                "  \\item Całki z parametryzacji i Darboux $\\to$ \\hyperref[dzien:6]{Dzień 6}; "
                "Wzór całkowy Cauchy'ego i Taylora $\\to$ \\hyperref[dzien:8]{Dzień 8};\n"
                "  \\item Liouville, maksimum, identyczność $\\to$ \\hyperref[dzien:9]{Dzień 9}; "
                "Szeregi Laurenta, osobliwości, residua $\\to$ \\hyperref[dzien:10]{Dzień 10};\n"
                "  \\item $\\Res_\\infty$ i całki wymierne $\\to$ \\hyperref[dzien:11]{Dzień 11}; "
                "Całki trygonometryczne, Jordan, kontur wcięty $\\to$ \\hyperref[dzien:12]{Dzień 12}; "
                "Rouché i zasada argumentu $\\to$ \\hyperref[dzien:13]{Dzień 13}.\n"
                "\\end{itemize}\n"
                "\\end{wykbox}\n"
            )

        out_path = GEN_DIR / f"day{day_num:02d}_full.tex"
        out_path.write_text("\n".join(lines), encoding="utf-8")

    # Kontrola kompletności: 76/76 unikalnych zadań!
    assert len(used_keys) == 76, f"Expected 76 scheduled tasks, got {len(used_keys)}"
    assert set(used_keys) == set(all_tasks.keys()), f"Mismatch: {set(all_tasks.keys()) ^ set(used_keys)}"
    print("OK: Generated day01_full.tex .. day14_full.tex covering ALL 76/76 verified tasks (0 missing, 0 duplicates)!")


if __name__ == "__main__":
    main()
