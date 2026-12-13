"""
Wykres do prezentacji „Konkurencja i symbioza”:
Model symbiozy z nasyceniem typu Hollinga II (naprawa „wybuchu” populacji):
    dN1/dt = r1 * N1 * (1 - N1/K1 + (b12 * N2) / (1 + c12 * N2))
    dN2/dt = r2 * N2 * (1 - N2/K2 + (b21 * N1) / (1 + c21 * N1))

Dla tych samych dużych parametrów b12 = b21 = 0.8 (które w klasycznym modelu
powodowały ucieczkę do nieskończoności) układ stabilizuje się w skończonym stanie.
Zapisuje wykres ../wykresy/symbioza_3_nasycenie.png.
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

r1, r2 = 1.0, 1.0
k1, k2 = 2.0, 2.0
b12, b21 = 0.8, 0.8
c12, c21 = 0.4, 0.4  # maksymalna premia b_ij / c_ij = 2,0 => sufit N_i <= 6,0


def fmt_pl(wartosc, miejsca=2):
    """Formatuje liczbę z polskim przecinkiem dziesiętnym."""
    return f"{wartosc:.{miejsca}f}".replace(".", ",")


def pochodna_n1(n1, n2):
    """Pierwsze równanie symbiozy z nasyceniem Hollinga II."""
    korzysc = (b12 * n2) / (1.0 + c12 * n2)
    return r1 * n1 * (1.0 - n1 / k1 + korzysc)


def pochodna_n2(n1, n2):
    """Drugie równanie symbiozy z nasyceniem Hollinga II."""
    korzysc = (b21 * n1) / (1.0 + c21 * n1)
    return r2 * n2 * (1.0 - n2 / k2 + korzysc)


def symuluj_z_nasyceniem(n1_start, n2_start, czas_koncowy=8.0, krok_czasu=0.005):
    """Symulacja numeryczna schematem Eulera w przód."""
    liczba_krokow = int(round(czas_koncowy / krok_czasu))
    os_czasu = np.linspace(0.0, czas_koncowy, liczba_krokow + 1)

    n1 = n1_start
    n2 = n2_start
    przebieg_n1 = [n1]
    przebieg_n2 = [n2]

    for _ in range(liczba_krokow):
        dn1_dt = pochodna_n1(n1, n2)
        dn2_dt = pochodna_n2(n1, n2)
        n1 = max(0.0, n1 + krok_czasu * dn1_dt)
        n2 = max(0.0, n2 + krok_czasu * dn2_dt)
        przebieg_n1.append(n1)
        przebieg_n2.append(n2)

    return os_czasu, np.array(przebieg_n1), np.array(przebieg_n2)


def generuj_wykres():
    x_max, y_max = 6.6, 6.6
    n_row = (1.4 + np.sqrt(1.4**2 + 4.0 * 0.4 * 2.0)) / (2.0 * 0.4)
    sufit = k1 * (1.0 + b12 / c12)  # 6,0

    fig, (ax_faz, ax_czas) = plt.subplots(1, 2, figsize=(11.2, 4.5))

    siatka_1 = np.linspace(0.3, x_max - 0.15, 16)
    siatka_2 = np.linspace(0.3, y_max - 0.15, 16)
    mat_n1, mat_n2 = np.meshgrid(siatka_1, siatka_2)
    skladowa_1 = pochodna_n1(mat_n1, mat_n2)
    skladowa_2 = pochodna_n2(mat_n1, mat_n2)
    dlugosc = np.hypot(skladowa_1, skladowa_2)
    dlugosc = np.where(dlugosc == 0.0, 1.0, dlugosc)

    ax_faz.quiver(
        mat_n1,
        mat_n2,
        skladowa_1 / dlugosc,
        skladowa_2 / dlugosc,
        color="gray",
        alpha=0.42,
        scale=24,
        width=0.0035,
    )

    os_n = np.linspace(0.0, x_max, 300)
    izoklina_1_n1 = k1 * (1.0 + (b12 * os_n) / (1.0 + c12 * os_n))
    izoklina_2_n2 = k2 * (1.0 + (b21 * os_n) / (1.0 + c21 * os_n))

    ax_faz.plot(izoklina_1_n1, os_n, color="tab:red", ls="--", lw=1.9, label=r"izoklina $\dot{N}_1 = 0$")
    ax_faz.plot(os_n, izoklina_2_n2, color="tab:blue", ls="--", lw=1.9, label=r"izoklina $\dot{N}_2 = 0$")
    ax_faz.axvline(sufit, color="0.45", ls=":", lw=1.4, label=r"asymptoty izoklin ($= 6$)")
    ax_faz.axhline(sufit, color="0.45", ls=":", lw=1.4)

    for n1_0, n2_0 in [(0.4, 5.5), (5.8, 0.5), (6.2, 6.2), (3.0, 0.4)]:
        _, tn1, tn2 = symuluj_z_nasyceniem(n1_0, n2_0, czas_koncowy=8.0)
        ax_faz.plot(tn1, tn2, color="0.35", lw=1.1, alpha=0.65)

    # Start (1,0; 0,5) rozdziela wizualnie krzywe N1(t) i N2(t) na wykresie czasowym
    t, gn1, gn2 = symuluj_z_nasyceniem(1.0, 0.5, czas_koncowy=8.0)
    ax_faz.plot(gn1, gn2, color="darkorange", lw=2.6, label="trajektoria (1,0; 0,5)")
    ax_faz.scatter([gn1[0]], [gn2[0]], color="darkorange", s=65, zorder=6)
    ax_faz.annotate(
        "",
        xy=(gn1[191], gn2[191]),
        xytext=(gn1[190], gn2[190]),
        arrowprops=dict(arrowstyle="-|>", color="darkorange", lw=2.0, mutation_scale=14),
    )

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
        [n_row],
        [n_row],
        facecolor="darkgreen",
        edgecolor="black",
        s=90,
        lw=1.5,
        zorder=8,
        label=f"stabilny: ({fmt_pl(n_row)}; {fmt_pl(n_row)})",
    )

    ax_faz.set_xlim(-0.15, x_max)
    ax_faz.set_ylim(-0.15, y_max)
    ax_faz.set_xlabel(r"Populacja 1 ($N_1$)")
    ax_faz.set_ylabel(r"Populacja 2 ($N_2$)")
    ax_faz.set_title("Portret fazowy ($b_{12}=b_{21}=0{,}8,\\; c_{12}=c_{21}=0{,}4$)")
    ax_faz.legend(loc="lower right", fontsize=8.4, framealpha=0.94)
    ax_faz.grid(True, ls="--", alpha=0.35)

    ax_czas.plot(t, gn1, color="tab:red", lw=2.3, label=r"$N_1(t)$ (gatunek 1)")
    ax_czas.plot(t, gn2, color="tab:blue", lw=2.3, label=r"$N_2(t)$ (gatunek 2)")
    ax_czas.axhline(k1, color="0.45", ls=":", lw=1.6, label="samotna pojemność $K_1=K_2=2{,}0$")
    ax_czas.axhline(
        n_row,
        color="darkgreen",
        ls="--",
        lw=1.7,
        label=rf"stabilna równowaga $\bar{{N}} \approx {fmt_pl(n_row)}$",
    )
    ax_czas.set_xlabel("Czas $t$")
    ax_czas.set_ylabel(r"Liczebność $N_i(t)$")
    ax_czas.set_title("Brak wybuchu dzięki nasyceniu (start (1,0; 0,5))")
    ax_czas.set_ylim(0.0, 5.4)
    ax_czas.legend(loc="lower right", fontsize=9.2, framealpha=0.94)
    ax_czas.grid(True, ls="--", alpha=0.35)

    plt.tight_layout()
    plt.savefig(KATALOG_WYKRESOW / "symbioza_3_nasycenie.png", dpi=220)
    plt.close()


if __name__ == "__main__":
    generuj_wykres()
    print("Wygenerowano wykres symbiozy z nasyceniem w:", KATALOG_WYKRESOW)
