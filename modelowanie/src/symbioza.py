"""
Wykresy do prezentacji „Konkurencja i symbioza”:
Klasyczny model symbiozy (mutualizm fakultatywny):
    dN1/dt = r1 * N1 * (1 - N1/K1 + b12 * N2)
    dN2/dt = r2 * N2 * (1 - N2/K2 + b21 * N1)

Generuje dwa rysunki (portret fazowy + przebieg czasowy) do katalogu ../wykresy:
  1. symbioza_1_koegzystencja.png (b12 * b21 * K1 * K2 < 1)
  2. symbioza_2_wybuch.png        (b12 * b21 * K1 * K2 > 1)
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


def pochodna_n1(n1, n2, r1, k1, b12):
    """Pierwsze równanie układu symbiozy: dN1/dt."""
    return r1 * n1 * (1.0 - n1 / k1 + b12 * n2)


def pochodna_n2(n1, n2, r2, k2, b21):
    """Drugie równanie układu symbiozy: dN2/dt."""
    return r2 * n2 * (1.0 - n2 / k2 + b21 * n1)


def symuluj_symbioze(
    n1_start,
    n2_start,
    r1,
    r2,
    k1,
    k2,
    b12,
    b21,
    czas_koncowy=12.0,
    krok_czasu=0.005,
    limit_wartosci=50.0,
):
    """Symulacja schematem Eulera w przód (z bezpiecznym przerwaniem przy wybuchu)."""
    liczba_krokow = int(round(czas_koncowy / krok_czasu))
    n1 = n1_start
    n2 = n2_start

    czasy = [0.0]
    przebieg_n1 = [n1]
    przebieg_n2 = [n2]

    for krok in range(1, liczba_krokow + 1):
        dn1_dt = pochodna_n1(n1, n2, r1, k1, b12)
        dn2_dt = pochodna_n2(n1, n2, r2, k2, b21)
        n1 = max(0.0, n1 + krok_czasu * dn1_dt)
        n2 = max(0.0, n2 + krok_czasu * dn2_dt)
        if n1 > limit_wartosci or n2 > limit_wartosci:
            break
        czasy.append(krok * krok_czasu)
        przebieg_n1.append(n1)
        przebieg_n2.append(n2)

    return np.array(czasy), np.array(przebieg_n1), np.array(przebieg_n2)


def rysuj_pole_symbiozy(ax, r1, r2, k1, k2, b12, b21, x_max, y_max):
    """Rysuje znormalizowane pole kierunków w pierwszej ćwiartce."""
    siatka_1 = np.linspace(0.25, x_max - 0.15, 16)
    siatka_2 = np.linspace(0.25, y_max - 0.15, 16)
    mat_n1, mat_n2 = np.meshgrid(siatka_1, siatka_2)

    skladowa_1 = pochodna_n1(mat_n1, mat_n2, r1, k1, b12)
    skladowa_2 = pochodna_n2(mat_n1, mat_n2, r2, k2, b21)
    dlugosc = np.hypot(skladowa_1, skladowa_2)
    dlugosc = np.where(dlugosc == 0.0, 1.0, dlugosc)

    ax.quiver(
        mat_n1,
        mat_n2,
        skladowa_1 / dlugosc,
        skladowa_2 / dlugosc,
        color="gray",
        alpha=0.42,
        scale=24,
        width=0.0035,
    )


def dodaj_strzalke(ax, n1, n2, kolor, indeks):
    """Dodaje strzałkę kierunku ruchu wzdłuż trajektorii."""
    ax.annotate(
        "",
        xy=(n1[indeks + 1], n2[indeks + 1]),
        xytext=(n1[indeks], n2[indeks]),
        arrowprops=dict(arrowstyle="-|>", color=kolor, lw=2.0, mutation_scale=14),
    )


# ---------------------------------------------------------------------------
# PRZYPADEK 1: Stabilna koegzystencja (b12 * b21 * K1 * K2 < 1)
# ---------------------------------------------------------------------------
def wykres_symbioza_koegzystencja():
    r1, r2 = 0.8, 0.8
    k1, k2 = 2.0, 2.0
    b12, b21 = 0.25, 0.20  # b12 * b21 * K1 * K2 = 0.20 < 1
    x_max, y_max = 5.5, 5.5

    mianownik = 1.0 - b12 * b21 * k1 * k2
    n1_row = k1 * (1.0 + b12 * k2) / mianownik  # 3.75 > K1 = 2.0
    n2_row = k2 * (1.0 + b21 * k1) / mianownik  # 3.50 > K2 = 2.0

    fig, (ax_faz, ax_czas) = plt.subplots(1, 2, figsize=(11.2, 4.5))

    rysuj_pole_symbiozy(ax_faz, r1, r2, k1, k2, b12, b21, x_max, y_max)

    os_n1 = np.linspace(0.0, x_max, 250)
    ax_faz.plot(os_n1, (os_n1 / k1 - 1.0) / b12, color="tab:red", ls="--", lw=1.9, label=r"izoklina $\dot{N}_1 = 0$")
    ax_faz.plot(os_n1, k2 * (1.0 + b21 * os_n1), color="tab:blue", ls="--", lw=1.9, label=r"izoklina $\dot{N}_2 = 0$")

    for n1_0, n2_0 in [(0.4, 4.6), (4.8, 0.6), (5.2, 5.1), (2.2, 0.3)]:
        _, tn1, tn2 = symuluj_symbioze(n1_0, n2_0, r1, r2, k1, k2, b12, b21, czas_koncowy=12.0)
        ax_faz.plot(tn1, tn2, color="0.35", lw=1.1, alpha=0.65)

    t, gn1, gn2 = symuluj_symbioze(0.5, 0.8, r1, r2, k1, k2, b12, b21, czas_koncowy=8.0)
    ax_faz.plot(gn1, gn2, color="darkorange", lw=2.6, label="trajektoria (0,5; 0,8)")
    ax_faz.scatter([gn1[0]], [gn2[0]], color="darkorange", s=65, zorder=6)
    dodaj_strzalke(ax_faz, gn1, gn2, "darkorange", 220)

    ax_faz.scatter(
        [0.0, k1, 0.0],
        [0.0, 0.0, k2],
        facecolor="white",
        edgecolor="black",
        s=70,
        lw=1.6,
        zorder=7,
        label="niestabilny / siodło",
    )
    ax_faz.scatter(
        [n1_row],
        [n2_row],
        facecolor="darkgreen",
        edgecolor="black",
        s=90,
        lw=1.5,
        zorder=8,
        label=f"stabilny: ({fmt_pl(n1_row)}; {fmt_pl(n2_row)})",
    )

    ax_faz.set_xlim(-0.15, x_max)
    ax_faz.set_ylim(-0.15, y_max)
    ax_faz.set_xlabel(r"Populacja 1 ($N_1$)")
    ax_faz.set_ylabel(r"Populacja 2 ($N_2$)")
    ax_faz.set_title("Portret fazowy ($b_{12}b_{21}K_1K_2 = 0{,}20 < 1$)")
    ax_faz.legend(loc="lower right", fontsize=8.8, framealpha=0.94)
    ax_faz.grid(True, ls="--", alpha=0.35)

    ax_czas.plot(t, gn1, color="tab:red", lw=2.3, label=r"$N_1(t)$ (gatunek 1)")
    ax_czas.plot(t, gn2, color="tab:blue", lw=2.3, label=r"$N_2(t)$ (gatunek 2)")
    ax_czas.axhline(k1, color="0.45", ls=":", lw=1.7, label="samotna pojemność $K_1 = K_2 = 2{,}0$")
    ax_czas.axhline(n1_row, color="tab:red", ls="--", alpha=0.6, label=rf"$\bar{{N}}_1 = {fmt_pl(n1_row)} > K_1$")
    ax_czas.axhline(n2_row, color="tab:blue", ls="--", alpha=0.6, label=rf"$\bar{{N}}_2 = {fmt_pl(n2_row)} > K_2$")
    ax_czas.set_xlabel("Czas $t$")
    ax_czas.set_ylabel(r"Liczebność $N_i(t)$")
    ax_czas.set_title("Przebieg czasowy dla startu (0,5; 0,8)")
    ax_czas.set_ylim(0.0, 4.4)
    ax_czas.legend(loc="lower right", fontsize=9.0, framealpha=0.94)
    ax_czas.grid(True, ls="--", alpha=0.35)

    plt.tight_layout()
    plt.savefig(KATALOG_WYKRESOW / "symbioza_1_koegzystencja.png", dpi=220)
    plt.close()


# ---------------------------------------------------------------------------
# PRZYPADEK 2: Wybuch populacji w skończonym czasie (b12 * b21 * K1 * K2 > 1)
# ---------------------------------------------------------------------------
def wykres_symbioza_wybuch():
    r1, r2 = 1.0, 1.0
    k1, k2 = 2.0, 2.0
    b12, b21 = 0.8, 0.8  # b12 * b21 * K1 * K2 = 2.56 > 1
    x_max, y_max = 6.0, 6.0

    gamma = r1 * (b12 - 1.0 / k1)
    n0 = 1.0
    czas_wybuchu = np.log((1.0 + gamma * n0) / (gamma * n0))

    fig, (ax_faz, ax_czas) = plt.subplots(1, 2, figsize=(11.2, 4.5))

    rysuj_pole_symbiozy(ax_faz, r1, r2, k1, k2, b12, b21, x_max, y_max)

    os_n1 = np.linspace(0.0, x_max, 250)
    ax_faz.plot(os_n1, (os_n1 / k1 - 1.0) / b12, color="tab:red", ls="--", lw=1.9, label=r"izoklina $\dot{N}_1 = 0$")
    ax_faz.plot(os_n1, k2 * (1.0 + b21 * os_n1), color="tab:blue", ls="--", lw=1.9, label=r"izoklina $\dot{N}_2 = 0$")

    for n1_0, n2_0 in [(0.4, 2.5), (2.8, 0.5), (0.3, 0.8), (1.8, 0.3)]:
        _, tn1, tn2 = symuluj_symbioze(
            n1_0, n2_0, r1, r2, k1, k2, b12, b21, czas_koncowy=5.0, krok_czasu=0.001, limit_wartosci=10.0
        )
        ax_faz.plot(tn1, tn2, color="0.35", lw=1.1, alpha=0.65)

    t, gn1, gn2 = symuluj_symbioze(
        n0, n0, r1, r2, k1, k2, b12, b21, czas_koncowy=3.0, krok_czasu=0.0005, limit_wartosci=30.0
    )
    ax_faz.plot(gn1, gn2, color="darkorange", lw=2.6, label=r"start (1; 1) — ucieczka do $\infty$")
    ax_faz.scatter([n0], [n0], color="darkorange", s=65, zorder=6)
    indeks_strzalki = int(np.argmin(np.abs(gn1 - 3.6)))
    dodaj_strzalke(ax_faz, gn1, gn2, "darkorange", indeks_strzalki)

    ax_faz.scatter(
        [0.0, k1, 0.0],
        [0.0, 0.0, k2],
        facecolor="white",
        edgecolor="black",
        s=70,
        lw=1.6,
        zorder=7,
        label="niestabilny / siodło",
    )
    ax_faz.text(
        2.05,
        4.45,
        "brak przecięcia\nizoklin w $\\mathbb{R}_+^2$",
        fontsize=10.5,
        bbox=dict(boxstyle="round,pad=0.35", fc="white", ec="0.5", alpha=0.93),
    )

    ax_faz.set_xlim(-0.15, x_max)
    ax_faz.set_ylim(-0.15, y_max)
    ax_faz.set_xlabel(r"Populacja 1 ($N_1$)")
    ax_faz.set_ylabel(r"Populacja 2 ($N_2$)")
    ax_faz.set_title("Portret fazowy ($b_{12}b_{21}K_1K_2 = 2{,}56 > 1$)")
    ax_faz.legend(loc="lower right", fontsize=8.8, framealpha=0.94)
    ax_faz.grid(True, ls="--", alpha=0.35)

    # Ten sam kolor pomarańczowy co trajektoria na portrecie fazowym
    ax_czas.plot(t, gn1, color="darkorange", lw=2.7, label=r"$N_1(t) = N_2(t)$ (start symetryczny)")
    ax_czas.axvline(
        czas_wybuchu,
        color="black",
        ls="--",
        lw=1.9,
        label=rf"asymptota pionowa $t^* \approx {fmt_pl(czas_wybuchu)}$",
    )
    ax_czas.set_xlabel("Czas $t$")
    ax_czas.set_ylabel(r"Liczebność $N_1(t) = N_2(t)$")
    ax_czas.set_title("Wybuch w skończonym czasie ($N_0 = 1{,}0$)")
    ax_czas.set_xlim(0.0, 1.75)
    ax_czas.set_ylim(0.0, 26.0)
    ax_czas.legend(loc="upper left", fontsize=9.6, framealpha=0.94)
    ax_czas.grid(True, ls="--", alpha=0.35)

    plt.tight_layout()
    plt.savefig(KATALOG_WYKRESOW / "symbioza_2_wybuch.png", dpi=220)
    plt.close()


if __name__ == "__main__":
    wykres_symbioza_koegzystencja()
    wykres_symbioza_wybuch()
    print("Wygenerowano wykresy symbiozy w:", KATALOG_WYKRESOW)
