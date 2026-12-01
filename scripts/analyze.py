import pandas as pd
import matplotlib.pyplot as plt

DATA_PATH = "data/processed/agri_employment_clean.csv"
OUT_DIR = "outputs"

COLORS = {
    "Madagascar": "#1F3864",
    "Kenya": "#BF8F00",
    "Tanzania": "#548235",
    "Mozambique": "#C00000",
}


def load_data():
    return pd.read_csv(DATA_PATH)


def plot_evolution(df):
    plt.figure(figsize=(10, 6))

    for country, country_df in df.groupby("Pays"):
        is_madagascar = country == "Madagascar"
        plt.plot(
            country_df["Annee"],
            country_df["Taux_emploi_agricole"],
            label=country,
            color=COLORS.get(country),
            linestyle="-" if is_madagascar else "--",
            linewidth=3 if is_madagascar else 1.5,
        )

    plt.title("Part de l'emploi agricole dans l'emploi total")
    plt.xlabel("Année")
    plt.ylabel("Pourcentage (%)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/evolution_emploi_agricole.png", dpi=150)
    plt.close()


def plot_madagascar_by_decade(df):
    mdg = df[df["Pays"] == "Madagascar"].copy()
    mdg["Decennie"] = (mdg["Annee"] // 10) * 10
    averages = mdg.groupby("Decennie")["Taux_emploi_agricole"].mean()

    plt.figure(figsize=(8, 5))
    averages.plot(kind="bar", color="#1F3864")
    plt.title("Emploi agricole à Madagascar : moyenne par décennie")
    plt.xlabel("Décennie")
    plt.ylabel("Pourcentage moyen (%)")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/madagascar_par_decennie.png", dpi=150)
    plt.close()


def print_summary(df):
    mdg = df[df["Pays"] == "Madagascar"].sort_values("Annee")

    if mdg.empty:
        print("Aucune donnée disponible pour Madagascar.")
        return

    first = mdg.iloc[0]
    last = mdg.iloc[-1]
    change = last["Taux_emploi_agricole"] - first["Taux_emploi_agricole"]

    print("\n--- Madagascar ---")
    print(f"{int(first['Annee'])} : {first['Taux_emploi_agricole']:.1f} %")
    print(f"{int(last['Annee'])} : {last['Taux_emploi_agricole']:.1f} %")
    print(
        f"Variation : {change:+.1f} points "
        f"entre {int(first['Annee'])} et {int(last['Annee'])}"
    )

    latest = df.sort_values("Annee").groupby("Pays").last()
    print("\n--- Dernière année disponible par pays ---")
    print(latest["Taux_emploi_agricole"].sort_values(ascending=False).round(1))


if __name__ == "__main__":
    data = load_data()
    plot_evolution(data)
    plot_madagascar_by_decade(data)
    print_summary(data)
    print("\nGraphiques enregistrés dans outputs/.")
