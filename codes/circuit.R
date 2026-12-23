# Le circuit : une relance de 20
revenu <- function(G, I = 40, t = 0.25, c = 0.8, C0 = 20) {
  (C0 + I + G) / (1 - c * (1 - t))
}
Y <- c(avant = revenu(100), apres = revenu(120))
print(Y)
vagues <- 20 * 0.6^(0:5)          # les six premiers tours de dépense
print(round(cumsum(vagues), 2))
solde <- 0.25 * Y - c(100, 120)   # impôts moins dépenses publiques
print(round(solde, 2))
