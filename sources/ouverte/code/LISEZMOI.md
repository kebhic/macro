# Données et contrôles

- `algerie_change_prix_1970_2024.csv` : prix officiel du dollar en dinars (PA.NUS.FCRF), indices des prix à la consommation d'Algérie et des États-Unis (FP.CPI.TOTL, 2010 = 100). Banque mondiale.
- `niveaux_prix_2024.csv` : pour 180 pays, en 2024, revenu par habitant en dollars internationaux courants (NY.GDP.PCAP.PP.CD), facteur de parité (PA.NUS.PPP) et prix du dollar (PA.NUS.FCRF). Banque mondiale. Écartés : le Liberia, le Zimbabwe et la Bulgarie, où le facteur et le change ne sont pas dans la même unité, et les pays où l'une des trois valeurs manque.

- `algerie_reserves_dollar_2002_2025.csv` : réserves de change hors or, en milliards de dollars (FI.RES.XGLD.CD), prix officiel du dollar (PA.NUS.FCRF), prix de l'euro en dollars (inverse de PA.NUS.FCRF pour la zone euro), Banque mondiale ; base monétaire de fin d'année en milliards de dinars, Banque d'Algérie.
- `algerie_base_credit_etat.csv` : base monétaire et crédits nets de la Banque d'Algérie à l'État, fin d'année, en milliards de dinars (bulletin hors série de 2022 ; rapport annuel 2024 à partir de 2021).

`python3 verif_ch01.py` refait les nombres du chapitre 1, `python3 verif_ch02.py` ceux du chapitre 2, `python3 verif_ch03.py` ceux du chapitre 3.

- `algerie_dette_exterieure_1980_2024.csv` : dette extérieure totale (DT.DOD.DECT.CD) et PIB (NY.GDP.MKTP.CD) en milliards de dollars, prix officiel du dollar, indice des prix (2010 = 100). Banque mondiale.
- `algerie_monnaie_coffre_2002_2025.csv` : monnaie au sens large en milliards de dinars (FM.LBL.BMNY.CN), réserves hors or en milliards de dollars, prix officiel du dollar. Banque mondiale.
- `algerie_euro_rue_banque_2017_2024.csv` : prix de l'euro en dinars, moyenne de l'année. `rue` : Square Algérie (médianes de prix publiés sur un forum, https://squarealgerie.com/historique). `banque` : Banque mondiale (dollar officiel et euro en dollars).
- `algerie_euro_rue_2025_2026.csv` : relevés de presse du prix de vente de l'euro au square Port-Saïd, avec la source de chaque ligne.

`python3 verif_ch04.py` refait les nombres du chapitre 4, `python3 verif_ch05.py` ceux du chapitre 5 (il emploie `algerie_monnaie_coffre_2002_2025.csv`).

- `maghreb_croissance_1995_2025.csv`, `euro_croissance_1995_2025.csv` : croissance du PIB réel, en % (NY.GDP.MKTP.KD.ZG). Banque mondiale.
- `euro_chomage_1999_2025.csv` : chômage, en % de la population active, estimation de l'OIT (SL.UEM.TOTL.ZS). Banque mondiale.

`python3 verif_ch06.py` refait les nombres du chapitre 6.
