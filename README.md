# Emploi agricole à Madagascar (1991-2025)

Ce projet suit l'évolution de la part des personnes qui travaillent dans l'agriculture à Madagascar. Il compare Madagascar à trois pays voisins : le Kenya, la Tanzanie et le Mozambique.

## Données

Les données viennent de la Banque mondiale, dans la base *World Development Indicators*.

- Indicateur : [SL.AGR.EMPL.ZS](https://data.worldbank.org/indicator/SL.AGR.EMPL.ZS)
- Mesure : emploi dans l'agriculture, en pourcentage de l'emploi total.
- Source de l'estimation : Organisation internationale du Travail (OIT).

Le fichier d'origine est placé dans `data/raw/`. Le script de nettoyage crée le fichier utilisé pour l'analyse dans `data/processed/`.

## Traitement

Le projet utilise deux scripts :

1. `scripts/clean_data.py` garde les quatre pays retenus, transforme les données en format long et enregistre un fichier CSV.
2. `scripts/analyze.py` trace l'évolution de l'indicateur et calcule la moyenne par décennie pour Madagascar.

Les graphiques sont enregistrés dans `outputs/`.

## Graphiques

![Évolution de l'emploi agricole](outputs/evolution_emploi_agricole.png)

![Moyenne par décennie à Madagascar](outputs/madagascar_par_decennie.png)

Les valeurs affichées dans les graphiques et dans le résumé du script sont calculées à partir du fichier de données traité. Elles ne sont pas saisies manuellement dans le README.

## Outils

- Python
- Pandas
- Matplotlib

## Lancer le projet

Depuis le dossier du projet :

```bash
pip install -r requirements.txt
python scripts/clean_data.py
python scripts/analyze.py
```

## Auteur

Jules Adrien MAMAHY  
Licence en Économie-Gestion, parcours Économie — Université de Fianarantsoa.

[LinkedIn](https://linkedin.com/in/julesadrien.mamahy)
