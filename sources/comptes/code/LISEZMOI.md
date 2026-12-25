# Données du livre

- `algerie_comptes_2021_2024.csv` : production, consommation intermédiaire, valeur ajoutée, rémunération des salariés, impôts sur la production et excédent brut (revenu mixte compris), par branche et par secteur, 2021 à 2024, en millions de dinars courants. ONS, publication n° 1067, août 2025, recopiée par programme ; les identités comptables sont vérifiées sur les 352 lignes, à un million de dinars près.
- `algerie_pib_2021_2024.csv` : le PIB par la production, la dépense et le revenu, en millions de dinars courants. Même source. Les importations portent un signe moins.
- `algerie_volumes_2021_2024.csv` : chaque ligne du PIB aux prix de l'année et aux prix de l'année précédente, par branche, par grand secteur et par emploi, 2021 à 2024, en millions de dinars. Même source, pages 19 à 24 ; 230 lignes, additions vérifiées.
- `algerie_ipc_octobre_2026.csv` : poids (pour mille), indices (2001 = 100), hausses sur un mois et sur un an, pour les huit groupes et les quinze lignes de l'alimentation, ville d'Alger. ONS, indice des prix à la consommation n° 371. La colonne `part_2022` (en %) vient de l'enquête de l'ONS sur les dépenses des ménages, publication n° 1031, chiffres repris dans la presse (TSA, 24 octobre 2024).
- `algerie_revenu_epargne_2021_2024.csv` : du PIB au revenu disponible, à l'épargne et au solde avec l'étranger, 2021 à 2024, en millions de dinars courants. Même source que les comptes, page 18 pour le revenu ; les deux façons de calculer le solde donnent le même nombre.
- `algerie_emploi_2014_2024.csv` : actifs, occupés et chômeurs (en milliers) et taux de chômage publié (en %), neuf enquêtes de l'ONS, d'avril 2014 à octobre 2024. Une partie des chiffres vient de la presse qui cite l'ONS : voir la colonne `source`. Case vide : nombre non trouvé. Occupés de septembre 2016 : calculés par différence.

`python3 verif_ch01.py` refait tous les calculs du chapitre 1, `verif_ch02.py` ceux du chapitre 2, et ainsi de suite.
