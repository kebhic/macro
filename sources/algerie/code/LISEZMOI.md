# Données et contrôles

- `algerie_pib_editions.csv` : le PIB de l'Algérie en milliards de dinars courants, tel que publié à différentes dates. Sources : ONS (El Watan, décembre 2023, pour la base 1989 et la première publication en base 2001 ; comptes 2001-2023 ; n° 1067), FMI, rapport n° 25/270.
- `algerie_volumes_2021_2024.csv` : comptes de l'ONS n° 1067, en millions de dinars, aux prix de l'année précédente et aux prix courants.
- `algerie_public_prive_1999_2021.csv` : valeur ajoutée hors hydrocarbures, publique et privée, en milliards de dinars courants. ONS, série reconstituée à partir des bulletins de la PME (1999-2003 : données de 2004 ; 2004 : 2005 ; 2005-2009 : 2010 ; 2010 : 2011 ; 2011-2012 : 2013 ; 2013-2018 : 2019 ; 2019-2020 : 2021 ; 2021 : n° 42).
- `algerie_pme_2004_2022.csv` : nombre de PME en fin d'année, bulletins de la PME. Pour 2009, la valeur révisée (587 494) ; la première publiée était 625 069. Les professions libérales entrent en 2008.
- `algerie_prix_groupes_oct2026.csv` : hausse des prix sur un an, tout le pays, octobre 2026 (ONS n° 371), et parts du budget en 2011 et 2022. Les parts de 2011 des meubles et de l'éducation sont calculées par différence avec 2022.
- `algerie_ipc_alger_national_2025_2026.csv` : indices mensuels, base 2001 = 100 (ONS n° 371).
- `algerie_prix_1999_2025.csv` : hausse annuelle moyenne des prix à la consommation, en % (Banque mondiale).
- `algerie_emploi_declare_pme.csv` : emplois déclarés par les PME privées en fin d'année, salariés et employeurs (bulletins de la PME). Pas de valeur pour 2018.
- `algerie_emploi_2024_groupes.csv` : enquête emploi de l'ONS, octobre 2024, premiers résultats repris par la presse. Actifs en milliers. Les hommes actifs sont calculés par différence.
- `algerie_hydrocarbures_2020_2024.csv` : exportations d'hydrocarbures par produit, valeurs en millions de dollars et quantités (Banque d'Algérie, rapport annuel 2024, tableau 15).
- `algerie_commerce_2003_2022.csv` : exportations et importations de biens, douanes, en millions de dollars, reprises des bulletins de la PME (dernière valeur publiée ; 2017 et 2022 provisoires) ; prix annuel moyen du Brent (EIA).
- `algerie_autres_exportations_2020_2024.csv` : exportations de biens hors hydrocarbures, en millions de dinars, aux prix de l'année et aux prix de l'année précédente (ONS n° 1067). La valeur de 2020 est calculée avec le volume de 2021. Prix moyen du dollar.
- `algerie_budget_2022_2025.csv` : milliards de dinars. `rec_loi`, `dep_loi` : lois de finances initiales. `rec`, `fonds`, `hydro`, `dep` : recettes totales, versement au Fonds de régulation, recettes d'hydrocarbures, dépenses. Banque d'Algérie (rapport 2024) pour 2022-2024 ; 2025 calculé avec les parts du PIB de la Banque mondiale (26 %, « près de 10 % », 36,4 %, PIB de 37 389).

`python3 verif_ch01.py` refait tous les nombres du chapitre 1, `verif_ch02.py`, `verif_ch03.py`, `verif_ch04.py`, `verif_ch05.py` et `verif_ch06.py` ceux des chapitres 2 à 6.
