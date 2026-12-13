"""
Wykresy do prezentacji „Konkurencja i symbioza”:
Model konkurencji Lotki-Volterry w postaci ubezwymiarowionej:
    dx1/dt = r1 * x1 * (1 - x1 - a12 * x2)
    dx2/dt = r2 * x2 * (1 - x2 - a21 * x1)

Generuje trzy rysunki (portret fazowy + przebieg czasowy) do katalogu ../wykresy:
  1. konkurencja_1_wykluczenie.png   (a21 < 1 < a12)
  2. konkurencja_2_bistabilnosc.png  (a12 > 1, a21 > 1)
  3. konkurencja_3_koegzystencja.png (a12 < 1, a21 < 1)
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

KATALOG_WYKRESOW = Path(__file__).resolve().parent.parent / "wykresy"
KATALOG_WYKRESOW.mkdir(parents=True, exist_ok=True)

plt.rcParams.update(
    {
        "font.size": 11.5,
        "axes.titlesize": 12.5,
        "axes.labelsize": 11.5,
        "legend.fontsize": 10.0,
    }
)


def fmt_pl(wartosc, miejsca=2):
    """Formatuje liczbę z polskim przecinkiem dziesiętnym."""
    return f"{wartosc:.{miejsca}f}".replace(".", ",")


def pochodna_x1(x1, x2, r1, a12):
    """Pierwsze równanie układu konkurencji: dx1/dt."""
    return r1 * x1 * (1.0 - x1 - a12 * x2)


def pochodna_x2(x1, x2, r2, a21):
    """Drugie równanie układu konkurencji: dx2/dt."""
    return r2 * x2 * (1.0 - x2 - a21 * x1)


def symuluj_eulera(
    x1_start, x2_start, r1, r2, a12, a21, czas_koncowy=15.0, krok_czasu=0.01
):
    """Symulacja numeryczna schematem Eulera w przód."""
    liczba_krokow = int(round(czas_koncowy / krok_czasu))
    os_czasu = np.linspace(0.0, czas_koncowy, liczba_krokow + 1)

    x1 = x1_start
    x2 = x2_start
    przebieg_x1 = [x1]
    przebieg_x2 = [x2]

    for _ in range(liczba_krokow):
        dx1_dt = pochodna_x1(x1, x2, r1, a12)
        dx2_dt = pochodna_x2(x1, x2, r2, a21)
        x1 = max(0.0, x1 + krok_czasu * dx1_dt)
        x2 = max(0.0, x2 + krok_czasu * dx2_dt)
        przebieg_x1.append(x1)
        przebieg_x2.append(x2)

    return os_czasu, np.array(przebieg_x1), np.array(przebieg_x2)


def oblicz_separatryse(
    x1_siodlo, x2_siodlo, r1, r2, a12, a21, x_max, y_max, krok_czasu=0.005
):
    """Wyznacza separatrysę przez całkowanie wstecz od siodła wzdłuż wektora stabilnego."""
    macierz_jacobiego = np.array(
        [
            [-r1 * x1_siodlo, -r1 * a12 * x1_siodlo],
            [-r2 * a21 * x2_siodlo, -r2 * x2_siodlo],
        ]
    )
    wartosci_wlasne, wektory_wlasne = np.linalg.eig(macierz_jacobiego)
    indeks_stabilny = int(np.argmin(np.real(wartosci_wlasne)))
    wektor_stabilny = np.real(wektory_wlasne[:, indeks_stabilny])
    wektor_stabilny = wektor_stabilny / np.linalg.norm(wektor_stabilny)

    galezie = []
    for znak in (-1.0, 1.0):
        x1 = x1_siodlo + znak * 1e-3 * wektor_stabilny[0]
        x2 = x2_siodlo + znak * 1e-3 * wektor_stabilny[1]
        punkty_x1 = [x1_siodlo, x1]
        punkty_x2 = [x2_siodlo, x2]
        for _ in range(4000):
            dx1 = -pochodna_x1(x1, x2, r1, a12)
            dx2 = -pochodna_x2(x1, x2, r2, a21)
            x1 += krok_czasu * dx1
            x2 += krok_czasu * dx2
            if x1 < 0.0 or x2 < 0.0 or x1 > x_max or x2 > y_max:
                break
            punkty_x1.append(x1)
            punkty_x2.append(x2)
        galezie.append((np.array(punkty_x1), np.array(punkty_x2)))
    return galezie


def rysuj_pole_wektorowe(ax, r1, r2, a12, a21, x_max, y_max):
    """Rysuje znormalizowane pole kierunków (quiver) w pierwszej ćwiartce."""
    siatka_1 = np.linspace(0.06, x_max - 0.04, 16)
    siatka_2 = np.linspace(0.06, y_max - 0.04, 16)
    mat_x1, mat_x2 = np.meshgrid(siatka_1, siatka_2)

    skladowa_1 = pochodna_x1(mat_x1, mat_x2, r1, a12)
    skladowa_2 = pochodna_x2(mat_x1, mat_x2, r2, a21)
    dlugosc = np.hypot(skladowa_1, skladowa_2)
    dlugosc = np.where(dlugosc == 0.0, 1.0, dlugosc)

    ax.quiver(
        mat_x1,
        mat_x2,
        skladowa_1 / dlugosc,
        skladowa_2 / dlugosc,
        color="gray",
        alpha=0.42,
        scale=24,
        width=0.0035,
    )


def dodaj_strzalke_na_trajektorii(ax, x1, x2, kolor, indeks):
    """Dodaje grot strzałki wskazujący kierunek upływu czasu na trajektorii."""
    ax.annotate(
        "",
        xy=(x1[indeks + 1], x2[indeks + 1]),
        xytext=(x1[indeks], x2[indeks]),
        arrowprops=dict(arrowstyle="-|>", color=kolor, lw=2.0, mutation_scale=14),
    )


# ---------------------------------------------------------------------------
# PRZYPADEK 1: Wykluczenie jednego gatunku (a21 < 1 < a12)
# ---------------------------------------------------------------------------
def wykres_wykluczenie():
    r1, r2 = 1.0, 1.0
    a12, a21 = 1.6, 0.5
    x_max, y_max = 1.4, 1.35

    fig, (ax_faz, ax_czas) = plt.subplots(1, 2, figsize=(11.2, 4.5))

    rysuj_pole_wektorowe(ax_faz, r1, r2, a12, a21, x_max, y_max)

    os_x = np.linspace(0.0, x_max, 200)
    ax_faz.plot(os_x, (1.0 - os_x) / a12, color="tab:red", ls="--", lw=1.9, label=r"izoklina $\dot{x}_1 = 0$")
    ax_faz.plot(os_x, 1.0 - a21 * os_x, color="tab:blue", ls="--", lw=1.9, label=r"izoklina $\dot{x}_2 = 0$")

    for x1_0, x2_0 in [(0.15, 0.2), (1.15, 0.15), (1.2, 0.95), (0.35, 1.2)]:
        _, tx1, tx2 = symuluj_eulera(x1_0, x2_0, r1, r2, a12, a21, czas_koncowy=22.0)
        ax_faz.plot(tx1, tx2, color="0.35", lw=1.1, alpha=0.65)

    t, gx1, gx2 = symuluj_eulera(0.45, 0.10, r1, r2, a12, a21, czas_koncowy=20.0)
    ax_faz.plot(gx1, gx2, color="darkorange", lw=2.6, label="trajektoria ze startu (0,45; 0,10)")
    ax_faz.scatter([gx1[0]], [gx2[0]], color="darkorange", s=65, zorder=6)
    dodaj_strzalke_na_trajektorii(ax_faz, gx1, gx2, "darkorange", 130)
    dodaj_strzalke_na_trajektorii(ax_faz, gx1, gx2, "darkorange", 450)

    ax_faz.scatter(
        [0.0, 1.0],
        [0.0, 0.0],
        facecolor="white",
        edgecolor="black",
        s=70,
        lw=1.6,
        zorder=7,
        label="niestabilny / siodło",
    )
    ax_faz.scatter(
        [0.0],
        [1.0],
        facecolor="darkgreen",
        edgecolor="black",
        s=85,
        lw=1.5,
        zorder=8,
        label="stabilny: (0, 1)",
    )

    ax_faz.text(0.18, 0.18, "A", fontsize=12.5, fontweight="bold", color="0.2")
    ax_faz.text(0.68, 0.45, "B", fontsize=12.5, fontweight="bold", color="0.2")
    ax_faz.text(0.45, 1.12, "C", fontsize=12.5, fontweight="bold", color="0.2")

    ax_faz.set_xlim(-0.04, x_max)
    ax_faz.set_ylim(-0.04, y_max)
    ax_faz.set_xlabel(r"Gatunek 1 ($x_1 = N_1/K_1$)")
    ax_faz.set_ylabel(r"Gatunek 2 ($x_2 = N_2/K_2$)")
    ax_faz.set_title("Portret fazowy ($a_{12}=1{,}6,\\; a_{21}=0{,}5$)")
    ax_faz.legend(loc="upper right", fontsize=9.0, framealpha=0.94)
    ax_faz.grid(True, ls="--", alpha=0.35)

    ax_czas.plot(t, gx1, color="tab:red", lw=2.3, label=r"$x_1(t)$ (gatunek 1 — ginie)")
    ax_czas.plot(t, gx2, color="tab:blue", lw=2.3, label=r"$x_2(t)$ (gatunek 2 — wygrywa)")
    ax_czas.axhline(1.0, color="tab:blue", ls=":", alpha=0.6)
    ax_czas.set_xlabel("Czas $t$")
    ax_czas.set_ylabel(r"Ułamek pojemności $x_i(t)$")
    ax_czas.set_title("Przebieg czasowy dla startu (0,45; 0,10)")
    ax_czas.set_ylim(-0.05, 1.15)
    ax_czas.legend(loc="center right", fontsize=9.8, framealpha=0.94)
    ax_czas.grid(True, ls="--", alpha=0.35)

    plt.tight_layout()
    plt.savefig(KATALOG_WYKRESOW / "konkurencja_1_wykluczenie.png", dpi=220)
    plt.close()


# ---------------------------------------------------------------------------
# PRZYPADEK 2: Bistabilność i separatrysa (a12 > 1, a21 > 1)
# ---------------------------------------------------------------------------
def wykres_bistabilnosc():
    r1, r2 = 1.0, 1.0
    a12, a21 = 1.6, 1.4
    x_max, y_max = 1.25, 1.25

    x1_siodlo = (1.0 - a12) / (1.0 - a12 * a21)
    x2_siodlo = (1.0 - a21) / (1.0 - a12 * a21)

    fig = plt.figure(figsize=(11.4, 4.6))
    siatka_wykresow = fig.add_gridspec(2, 2, width_ratios=[1.15, 1.0], hspace=0.46, wspace=0.28)
    ax_faz = fig.add_subplot(siatka_wykresow[:, 0])
    ax_czas_a = fig.add_subplot(siatka_wykresow[0, 1])
    ax_czas_b = fig.add_subplot(siatka_wykresow[1, 1])

    rysuj_pole_wektorowe(ax_faz, r1, r2, a12, a21, x_max, y_max)

    os_x = np.linspace(0.0, x_max, 200)
    ax_faz.plot(os_x, (1.0 - os_x) / a12, color="tab:red", ls="--", lw=1.6, label=r"$\dot{x}_1 = 0$")
    ax_faz.plot(os_x, 1.0 - a21 * os_x, color="tab:blue", ls="--", lw=1.6, label=r"$\dot{x}_2 = 0$")

    galezie = oblicz_separatryse(x1_siodlo, x2_siodlo, r1, r2, a12, a21, x_max, y_max)
    for indeks, (sx, sy) in enumerate(galezie):
        ax_faz.plot(
            sx,
            sy,
            color="purple",
            ls="-.",
            lw=2.2,
            label="separatrysa" if indeks == 0 else None,
        )

    # Dwie wyróżnione trajektorie w odrębnych kolorach (pomarańczowy i morski),
    # aby nie mieszały się z czerwonym/niebieskim oznaczeniem x1, x2 na wykresach czasowych
    t_a, ax1, ax2 = symuluj_eulera(0.74, 0.28, r1, r2, a12, a21, czas_koncowy=16.0)
    t_b, bx1, bx2 = symuluj_eulera(0.28, 0.54, r1, r2, a12, a21, czas_koncowy=16.0)

    ax_faz.plot(
        ax1,
        ax2,
        color="darkorange",
        lw=2.5,
        marker="*",
        markevery=[0],
        markersize=12,
        markeredgecolor="black",
        markeredgewidth=0.7,
        label="start A ★ (wygrywa $x_1$)",
    )
    dodaj_strzalke_na_trajektorii(ax_faz, ax1, ax2, "darkorange", 180)

    ax_faz.plot(
        bx1,
        bx2,
        color="teal",
        lw=2.5,
        marker="s",
        markevery=[0],
        markersize=7.5,
        markeredgecolor="black",
        markeredgewidth=0.7,
        label="start B ■ (wygrywa $x_2$)",
    )
    dodaj_strzalke_na_trajektorii(ax_faz, bx1, bx2, "teal", 180)

    for x1_0, x2_0 in [(1.1, 0.6), (0.6, 1.1), (0.35, 0.12), (0.15, 0.35)]:
        _, tx1, tx2 = symuluj_eulera(x1_0, x2_0, r1, r2, a12, a21, czas_koncowy=18.0)
        ax_faz.plot(tx1, tx2, color="0.4", lw=1.0, alpha=0.55)

    ax_faz.scatter(
        [0.0, x1_siodlo],
        [0.0, x2_siodlo],
        facecolor="white",
        edgecolor="black",
        s=70,
        lw=1.6,
        zorder=8,
        label="niestabilny / siodło",
    )
    ax_faz.scatter(
        [1.0, 0.0],
        [0.0, 1.0],
        facecolor="darkgreen",
        edgecolor="black",
        s=85,
        lw=1.5,
        zorder=8,
        label="stabilny: (1, 0), (0, 1)",
    )
    ax_faz.annotate(
        f"siodło ({fmt_pl(x1_siodlo)}; {fmt_pl(x2_siodlo)})",
        xy=(x1_siodlo, x2_siodlo),
        xytext=(x1_siodlo + 0.08, x2_siodlo + 0.34),
        fontsize=9.2,
        arrowprops=dict(arrowstyle="->", color="black", lw=1.1),
    )

    ax_faz.set_xlim(-0.04, x_max)
    ax_faz.set_ylim(-0.04, y_max)
    ax_faz.set_xlabel(r"Gatunek 1 ($x_1$)")
    ax_faz.set_ylabel(r"Gatunek 2 ($x_2$)")
    ax_faz.set_title("Portret fazowy ($a_{12}=1{,}6,\\; a_{21}=1{,}4$)")
    ax_faz.legend(loc="upper right", fontsize=8.3, framealpha=0.94)
    ax_faz.grid(True, ls="--", alpha=0.35)

    ax_czas_a.plot(t_a, ax1, color="tab:red", lw=2.1, label=r"$x_1(t)$")
    ax_czas_a.plot(t_a, ax2, color="tab:blue", lw=2.1, label=r"$x_2(t)$")
    ax_czas_a.set_title("Start A ★ (0,74; 0,28): wygrywa gatunek 1", fontsize=10.8, color="darkorange")
    ax_czas_a.set_ylabel(r"$x_i(t)$")
    ax_czas_a.set_ylim(-0.05, 1.12)
    ax_czas_a.legend(loc="center right", fontsize=9.2)
    ax_czas_a.grid(True, ls="--", alpha=0.35)

    ax_czas_b.plot(t_b, bx1, color="tab:red", lw=2.1, label=r"$x_1(t)$")
    ax_czas_b.plot(t_b, bx2, color="tab:blue", lw=2.1, label=r"$x_2(t)$")
    ax_czas_b.set_title("Start B ■ (0,28; 0,54): wygrywa gatunek 2", fontsize=10.8, color="teal")
    ax_czas_b.set_xlabel("Czas $t$")
    ax_czas_b.set_ylabel(r"$x_i(t)$")
    ax_czas_b.set_ylim(-0.05, 1.12)
    ax_czas_b.legend(loc="center right", fontsize=9.2)
    ax_czas_b.grid(True, ls="--", alpha=0.35)

    fig.subplots_adjust(left=0.07, right=0.98, top=0.91, bottom=0.12)
    plt.savefig(KATALOG_WYKRESOW / "konkurencja_2_bistabilnosc.png", dpi=220)
    plt.close()


# ---------------------------------------------------------------------------
# PRZYPADEK 3: Stabilna koegzystencja (a12 < 1, a21 < 1)
# ---------------------------------------------------------------------------
def wykres_koegzystencja():
    r1, r2 = 1.0, 1.0
    a12, a21 = 0.5, 0.6
    x_max, y_max = 1.4, 1.4

    x1_row = (1.0 - a12) / (1.0 - a12 * a21)
    x2_row = (1.0 - a21) / (1.0 - a12 * a21)

    fig, (ax_faz, ax_czas) = plt.subplots(1, 2, figsize=(11.2, 4.5))

    rysuj_pole_wektorowe(ax_faz, r1, r2, a12, a21, x_max, y_max)

    os_x = np.linspace(0.0, x_max, 200)
    ax_faz.plot(os_x, (1.0 - os_x) / a12, color="tab:red", ls="--", lw=1.9, label=r"izoklina $\dot{x}_1 = 0$")
    ax_faz.plot(os_x, 1.0 - a21 * os_x, color="tab:blue", ls="--", lw=1.9, label=r"izoklina $\dot{x}_2 = 0$")

    for x1_0, x2_0 in [(0.1, 0.12), (1.25, 0.15), (1.25, 1.25), (0.95, 0.08)]:
        _, tx1, tx2 = symuluj_eulera(x1_0, x2_0, r1, r2, a12, a21, czas_koncowy=18.0)
        ax_faz.plot(tx1, tx2, color="0.35", lw=1.1, alpha=0.65)

    t, gx1, gx2 = symuluj_eulera(0.15, 0.90, r1, r2, a12, a21, czas_koncowy=14.0)
    ax_faz.plot(gx1, gx2, color="darkorange", lw=2.6, label="trajektoria ze startu (0,15; 0,90)")
    ax_faz.scatter([gx1[0]], [gx2[0]], color="darkorange", s=65, zorder=6)
    dodaj_strzalke_na_trajektorii(ax_faz, gx1, gx2, "darkorange", 140)

    ax_faz.scatter(
        [0.0, 1.0, 0.0],
        [0.0, 0.0, 1.0],
        facecolor="white",
        edgecolor="black",
        s=70,
        lw=1.6,
        zorder=7,
        label="niestabilny / siodło",
    )
    ax_faz.scatter(
        [x1_row],
        [x2_row],
        facecolor="darkgreen",
        edgecolor="black",
        s=90,
        lw=1.5,
        zorder=8,
        label=f"stabilny: ({fmt_pl(x1_row)}; {fmt_pl(x2_row)})",
    )

    ax_faz.set_xlim(-0.04, x_max)
    ax_faz.set_ylim(-0.04, y_max)
    ax_faz.set_xlabel(r"Gatunek 1 ($x_1 = N_1/K_1$)")
    ax_faz.set_ylabel(r"Gatunek 2 ($x_2 = N_2/K_2$)")
    ax_faz.set_title("Portret fazowy ($a_{12}=0{,}5,\\; a_{21}=0{,}6$)")
    ax_faz.legend(loc="upper right", fontsize=8.8, framealpha=0.94)
    ax_faz.grid(True, ls="--", alpha=0.35)

    ax_czas.plot(t, gx1, color="tab:red", lw=2.3, label=r"$x_1(t)$ (gatunek 1)")
    ax_czas.plot(t, gx2, color="tab:blue", lw=2.3, label=r"$x_2(t)$ (gatunek 2)")
    ax_czas.axhline(x1_row, color="tab:red", ls=":", alpha=0.75, label=rf"$\bar{{x}}_1 \approx {fmt_pl(x1_row)}$")
    ax_czas.axhline(x2_row, color="tab:blue", ls=":", alpha=0.75, label=rf"$\bar{{x}}_2 \approx {fmt_pl(x2_row)}$")
    ax_czas.set_xlabel("Czas $t$")
    ax_czas.set_ylabel(r"Ułamek pojemności $x_i(t)$")
    ax_czas.set_title("Przebieg czasowy dla startu (0,15; 0,90)")
    ax_czas.set_ylim(-0.05, 1.05)
    ax_czas.legend(loc="lower right", fontsize=9.6, framealpha=0.94)
    ax_czas.grid(True, ls="--", alpha=0.35)

    plt.tight_layout()
    plt.savefig(KATALOG_WYKRESOW / "konkurencja_3_koegzystencja.png", dpi=220)
    plt.close()


if __name__ == "__main__":
    wykres_wykluczenie()
    wykres_bistabilnosc()
    wykres_koegzystencja()
    print("Wygenerowano wykresy konkurencji w:", KATALOG_WYKRESOW)
