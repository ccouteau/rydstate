import csv
from pathlib import Path
import numpy as np

# 1. Chemin vers ton fichier CSV brut téléchargé depuis le NIST
CSV_PATH = Path(__file__).resolve().parent / "nist_data.csv"

# 2. Constantes physiques exactes pour 40Ca
# Seuil d'ionisation Ca II (4s 2S<1/2>) présent dans le fichier NIST (en Hartree)
I_HARTREE = 0.224654299701

# Masse réduite pour 40Ca (atomic_mass_u = 39.962590863 u)
M_E_U = 0.000548579909065
M_ION_U = 39.962590863 - M_E_U
R_CA_HARTREE = 0.5 * (M_ION_U / (M_ION_U + M_E_U))

L_MAP = {"s": 0, "p": 1, "d": 2, "f": 3, "g": 4}


def load_nist_series(csv_path: Path) -> dict[tuple[int, str, float], list[tuple[int, float, float]]]:
    """Lit le fichier NIST (CSV virgule ou tabulé) et retourne {(l, term, J): [(n, nu, mu), ...]}."""
    series: dict[tuple[int, str, float], list[tuple[int, float, float]]] = {}

    with csv_path.open("r", encoding="utf-8") as f:
        sample = f.read(1024)
        f.seek(0)
        delimiter = "\t" if "\t" in sample else ","
        reader = csv.reader(f, delimiter=delimiter)

        for row in reader:
            if len(row) < 5:
                continue
            # Nettoie l'encapsulation Excel ="..." si présente
            cleaned = [c[2:-1] if (c.startswith('="') and c.endswith('"')) else c for c in row]
            config, term, j_str, _, energy_str = cleaned[:5]

            if config.startswith("3p6."):
                config = config[4:]

            try:
                energy = float(energy_str)
            except ValueError:
                continue  # Ignore automatiquement la ligne d'en-tête si elle existe

            if energy >= I_HARTREE:
                continue

            parts = config.split(".")
            if len(parts) != 2 or parts[0] != "4s":
                continue

            nl = parts[1]
            l_char = nl[-1]
            if l_char not in L_MAP:
                continue

            try:
                n = int(nl[:-1])
                j_val = float(j_str)
            except ValueError:
                continue

            l_val = L_MAP[l_char]
            nu = float(np.sqrt(R_CA_HARTREE / (I_HARTREE - energy)))
            mu = n - nu
            series.setdefault((l_val, term, j_val), []).append((n, nu, mu))

    for key in series:
        series[key].sort(key=lambda x: x[0])
    return series


def fit_rydberg_ritz(
    points: list[tuple[int, float, float]], n_min: int, n_max: int, degree: int = 1
) -> tuple[list[float], float]:
    """Ajuste mu(nu) = mu_0 + mu_2/nu^2 (+ mu_4/nu^4) par moindres carrés."""
    sub = [(n, nu, mu) for (n, nu, mu) in points if n_min <= n <= n_max]
    nus = np.array([p[1] for p in sub])
    mus = np.array([p[2] for p in sub])

    if degree == 2:
        design = np.column_stack([np.ones_like(nus), 1.0 / nus**2, 1.0 / nus**4])
    else:
        design = np.column_stack([np.ones_like(nus), 1.0 / nus**2])

    coeffs, _, _, _ = np.linalg.lstsq(design, mus, rcond=None)
    residuals = mus - design @ coeffs
    rms_error = float(np.sqrt(np.mean(residuals**2)))

    padded = [round(float(c), 6) for c in coeffs] + [0.0] * (2 - degree)
    return padded, rms_error


if __name__ == "__main__":
    all_series = load_nist_series(CSV_PATH)

    # Définition des séries à ajuster : (nom_classe, clé_NIST, n_min, n_max, degré)
    targets = [
        ("Ca40_P0_HighN (4snp 3P0)", (1, "3P*", 0.0), 5, 8, 1),
        ("Ca40_D3_HighN (4snd 3D3)", (2, "3D", 3.0), 7, 20, 2),
        ("Ca40_F2_HighN (4snf 3F2)", (3, "3F*", 2.0), 5, 11, 1),
        ("Ca40_F3_HighN - canal 0 (4snf 1F3)", (3, "1F*", 3.0), 5, 22, 2),
        ("Ca40_F3_HighN - canal 1 (4snf 3F3)", (3, "3F*", 3.0), 5, 11, 1),
        ("Ca40_F4_HighN (4snf 3F4)", (3, "3F*", 4.0), 5, 11, 1),
    ]

    print("=== Résultats des ajustements Rydberg-Ritz depuis le NIST ===\n")
    for label, key, n_lo, n_hi, deg in targets:
        coeffs, rms = fit_rydberg_ritz(all_series[key], n_lo, n_hi, deg)
        print(f"# {label} | fit n={n_lo}..{n_hi} | erreur RMS sur mu = {rms:.2e}")
        print(f"eigen_quantum_defects = [\n    {coeffs},\n]\n")