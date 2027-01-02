# Données et contrôles

- `algerie_pib_investissement_1974_2019.csv` : `pib` et `investissement` en milliards de dollars constants de 2015, 1974 à 2019 (Banque mondiale, NY.GDP.MKTP.KD et NE.GDI.FTOT.KD).
- `algerie_consommation_2000_2025.csv` : consommation des ménages en milliards de dollars constants de 2015 (NE.CON.PRVT.KD), sa part dans le PIB en % (NE.CON.PRVT.ZS), population en millions (SP.POP.TOTL), hausse des prix à la consommation en % (FP.CPI.TOTL.ZG), taux des dépôts en % (FR.INR.DPST). Banque mondiale.

`python3 verif_ch01.py` refait les nombres du chapitre 1 (demande numpy).

- `algerie_or_livret_2000_2025.csv` : `or_dollars`, prix moyen annuel de l'once d'or (Banque mondiale, Pink Sheet, repris par gainesvillecoins.com) ; `dollar`, prix officiel du dollar en dinars (PA.NUS.FCRF, Banque mondiale, vide en 2025) ; `prix`, hausse des prix à la consommation en % ; `depot`, taux des dépôts en % ; `consommation` des ménages (milliards de dollars de 2015) ; `population` (millions) ; `euro_rue`, prix moyen de l'euro au marché parallèle, 2017 à 2024 (squarealgerie.com).

`python3 verif_ch02.py` refait les nombres du chapitre 2 (demande numpy).

- `algerie_vagues_2000_2019.csv` : `production` (PIB), `consommation` des ménages et `investissement` (FBCF), en milliards de dollars constants de 2015 (NY.GDP.MKTP.KD, NE.CON.PRVT.KD, NE.GDI.FTOT.KD) ; `revenu`, consommation divisée par sa part dans le PIB (NE.CON.PRVT.ZS), c'est-à-dire le PIB au prix de la consommation ; `baril`, prix moyen du Brent en dollars (EIA).

`python3 verif_ch03.py` refait les nombres du chapitre 3 (demande numpy).

- `algerie_prix_alger_2015_2024.csv` : indices des prix d'Alger, moyennes annuelles, base 100 en 2001 : `ensemble`, produits agricoles `frais`, produits alimentaires `industriels`, biens `manufactures`, `services`, et quatre postes, `pain` (pain et céréales), `electricite` (et gaz), `transports`, `postes` (et télécommunications). ONS, Collections statistiques n° 242, 2025, repris par twala.info.
- `algerie_ipc_mensuel_2015_2024.csv` : indices nationaux par mois, huit groupes et l'ensemble, base 100 en 2001. Même source.

`python3 verif_ch04.py` refait les nombres du chapitre 4 (demande numpy).

- `algerie_taux_dates.csv` : date d'effet et `taux` officiel en %. Jusqu'en avril 2020, le taux de réescompte (Banque d'Algérie, bulletin n° 56, tableau 6.2) ; ensuite le taux directeur (décisions du 28 août 2025 et du 7 janvier 2026, Algérie Éco).
- `algerie_taux_2000_2025.csv` : `prix`, hausse des prix à la consommation en % (FP.CPI.TOTL.ZG, Banque mondiale) ; `taux`, moyenne du taux officiel sur les jours de l'année.

`python3 verif_ch05.py` refait les nombres du chapitre 5 (demande numpy).
