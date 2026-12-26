# Code et données de Mathématiques du temps

- `algerie_dette_1999_2025.csv` : PIB en milliards de dinars courants (Banque mondiale, NY.GDP.MKTP.CN, CC BY 4.0) ; solde public et dette publique brute en % du PIB (FMI, GGXCNL_NGDP et GGXWDG_NGDP). Les dernières années sont des estimations. C'est le fichier de *Macroéconomie 3*.
- `algerie_pib_investissement_brent.csv` : PIB et investissement en milliards de dollars constants de 2015, 1974 à 2019 (Banque mondiale, NY.GDP.MKTP.KD et NE.GDI.FTOT.KD, CC BY 4.0) ; prix moyen du baril de Brent en dollars, 1990 à 2019 (EIA). Case vide : prix non repris.
- `algerie_population_1960_2024.csv` : population de l'Algérie en millions, 1960 à 2024 (Banque mondiale, SP.POP.TOTL, reprise par statmaster.org).
- `algerie_monnaie_prix_1970_2025.csv` : croissance de la monnaie au sens large et hausse des prix à la consommation, en % par an, 1970 à 2025 (Banque mondiale, FM.LBL.BMNY.ZG et FP.CPI.TOTL.ZG, reprises par agentdatahub.de). La valeur de 2001 pour la monnaie est une rupture de série.
- `algerie_chomage_prix_1991_2025.csv` : taux de chômage (estimation du BIT, en % des actifs) et hausse des prix à la consommation (en % par an), 1991 à 2025 (Banque mondiale, SL.UEM.TOTL.ZS et FP.CPI.TOTL.ZG, reprises par agentdatahub.de).

`python3 verif_ch01.py` refait tous les calculs du chapitre 1, `verif_ch02.py` ceux du chapitre 2, `verif_ch03.py` ceux du chapitre 3, `verif_ch04.py` ceux du chapitre 4, `verif_ch05.py` ceux du chapitre 5, `verif_ch06.py` ceux du chapitre 6 (il refait 20 000 économies inventées, en une minute), `verif_ch07.py` ceux du chapitre 7 (il fabrique 20 000 lacs, en une minute environ).
