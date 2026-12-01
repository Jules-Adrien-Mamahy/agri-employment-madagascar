import pandas as pd

RAW_PATH = "data/raw/agri_employment_worldbank.xls"
OUTPUT_PATH = "data/processed/agri_employment_clean.csv"

COUNTRIES = ["Madagascar", "Kenya", "Tanzania", "Mozambique"]


def clean():
    df = pd.read_excel(RAW_PATH, sheet_name="Data", header=3)

    year_cols = [col for col in df.columns if str(col).isdigit()]
    df = df[df["Country Name"].isin(COUNTRIES)]

    df_long = df.melt(
        id_vars=["Country Name", "Country Code"],
        value_vars=year_cols,
        var_name="Annee",
        value_name="Taux_emploi_agricole",
    )

    df_long["Annee"] = df_long["Annee"].astype(int)
    df_long = df_long.dropna(subset=["Taux_emploi_agricole"])
    df_long = df_long.sort_values(["Country Name", "Annee"])
    df_long = df_long.rename(
        columns={"Country Name": "Pays", "Country Code": "Code"}
    ).reset_index(drop=True)

    df_long.to_csv(OUTPUT_PATH, index=False)

    print(f"{len(df_long)} lignes enregistrées dans {OUTPUT_PATH}")
    print(df_long.groupby("Pays")["Annee"].agg(["min", "max", "count"]))


if __name__ == "__main__":
    clean()
