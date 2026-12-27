# Données et contrôles

- `algerie_budget_dette_fonds_1999_2025.csv` : `pib` en milliards de dinars courants ; `solde` et `dette` publics en % du PIB (Fonds monétaire international, Perspectives de l'économie mondiale) ; `fonds` : Fonds de régulation des recettes, solde de fin d'année en milliards de dinars (ministère des Finances, DGPP, pour 2000-2021 ; Banque mondiale, rapport d'automne 2026, pour 2022-2025).

`python3 verif_ch01.py` refait les nombres du chapitre 1.

- `algerie_quatre_mains_1999_2025.csv` : `pib` en milliards de dinars courants, `volume` (croissance du PIB réel, NY.GDP.MKTP.KD.ZG) et `prix` (hausse du déflateur du PIB, NY.GDP.DEFL.KD.ZG), en % (Banque mondiale) ; `solde` et `dette` publics en % du PIB (Fonds monétaire international).

`python3 verif_ch02.py` refait les nombres du chapitre 2.

- `algerie_soldes_brent_2000_2025.csv` : solde de l'`etat` et du `pays` (solde courant) en % du PIB (Fonds monétaire international) ; `brent` : prix moyen annuel du baril en dollars (EIA ; 2023 à 2025 arrondis au dollar).

`python3 verif_ch03.py` refait les nombres du chapitre 3.

`python3 verif_ch04.py` refait les nombres du chapitre 4 (les multiplicateurs de l'Algérie viennent d'Elkhdari, Souissi et Jewell, 2018, tableaux 4 et 6 ; ils sont écrits dans le code).

`python3 verif_ch05.py` refait les nombres du chapitre 5. Il lit le baril dans `algerie_soldes_brent_2000_2025.csv` et le fonds dans `algerie_budget_dette_fonds_1999_2025.csv`.

- `algerie_service_dette_1980_2024.csv` : service de la dette extérieure, en % des exportations de biens, de services et des revenus reçus (Banque mondiale, DT.TDS.DECT.EX.ZS). Vide de 1992 à 2004.

`python3 verif_ch06.py` refait les nombres du chapitre 6.

- `algerie_base_credit_etat.csv` : base monétaire et crédits nets de la Banque d'Algérie à l'État, fin d'année, en milliards de dinars (Banque d'Algérie, bulletin hors série de 2022 ; rapport annuel 2024 à partir de 2021).

`python3 verif_ch07.py` refait les nombres du chapitre 7.
