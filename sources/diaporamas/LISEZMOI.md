# Diaporamas de la Bibliothèque de macroéconomie

- `_ch01-A.qmd` à `_ch01-C.qmd` : le contenu des trois exposés du chapitre 1. `_ch02-A.qmd` à `_ch02-C.qmd` : ceux du chapitre 2. `_ch03-A.qmd` à `_ch03-C.qmd` : ceux du chapitre 3. `_ch04-A.qmd` à `_ch04-C.qmd` : ceux du chapitre 4. `_ch05-A.qmd` à `_ch05-C.qmd` : ceux du chapitre 5. `_ch06-A.qmd` à `_ch06-C.qmd` : ceux du chapitre 6. `_ch07-A.qmd` à `_ch07-C.qmd` : ceux du chapitre 7. `_ch08-A.qmd` à `_ch08-C.qmd` : ceux du chapitre 8. `_ch09-A.qmd` à `_ch09-C.qmd` : ceux du chapitre 9. `_ch10-A.qmd` à `_ch10-C.qmd` : ceux du chapitre 10. Pour *Macroéconomie 2*, les fichiers commencent par `_m2-` : `_m2-ch01-A.qmd` à `_m2-ch01-C.qmd` pour le chapitre 1, `_m2-ch02-A.qmd` à `_m2-ch02-C.qmd` pour le chapitre 2, `_m2-ch03-A.qmd` à `_m2-ch03-C.qmd` pour le chapitre 3, `_m2-ch04-A.qmd` à `_m2-ch04-C.qmd` pour le chapitre 4, `_m2-ch05-A.qmd` à `_m2-ch05-C.qmd` pour le chapitre 5, `_m2-ch06-A.qmd` à `_m2-ch06-C.qmd` pour le chapitre 6, `_m2-ch07-A.qmd` à `_m2-ch07-C.qmd` pour le chapitre 7, `_m2-ch08-A.qmd` à `_m2-ch08-C.qmd` pour le chapitre 8. Pour *Macroéconomie 3*, ils commencent par `_m3-` : `_m3-ch01-A.qmd` à `_m3-ch01-C.qmd` pour le chapitre 1, `_m3-ch02-A.qmd` à `_m3-ch02-C.qmd` pour le chapitre 2, et ainsi de suite. Pour *Comptes nationaux*, ils commencent par `_cn-` : `_cn-ch01-A.qmd` à `_cn-ch01-C.qmd` pour le chapitre 1, et ainsi de suite. **C'est ici que l'on modifie.** Pour *Mathématiques du temps*, ils commencent par `_mt-`. Pour *Lire l'économie algérienne par ses comptes*, ils commencent par `_al-`. Pour *Monnaie, banque et inflation*, ils commencent par `_mn-`. Pour *Économie ouverte et taux de change*, ils commencent par `_ou-`. Pour *Budget et dette publique*, ils commencent par `_bu-`. Pour *Commande optimale et programmation dynamique*, ils commencent par `_cm-`. Pour *Macroéconomie avancée 1*, ils commencent par `_ma-`.
- `ch07-A-clair.qmd`, `ch07-A-sombre.qmd`, etc. : les fichiers à compiler. Ils ne contiennent que l'en-tête.
- `theme.tex` : couleurs, polices, couverture et cadres. `mode-clair.tex` et `mode-sombre.tex` choisissent la version.
- `polices/` : Besley et Cabin (licence OFL), lues dans ce dossier. Rien à installer.

Compiler dans RStudio avec le bouton *Render*, ou dans un terminal (Quarto et LuaLaTeX ; R et Python ne sont pas appelés) :

    quarto render ch07-A-clair.qmd
    quarto render ch07-A-sombre.qmd
    quarto render ch07-A-clair.qmd -M handout:true -o ch07-A-imprimer.pdf

Les deux premières commandes donnent la version à projeter, par étapes. La troisième donne une page par diapositive.
