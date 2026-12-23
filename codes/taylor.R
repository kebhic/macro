# Désinflation sous une règle de taux
desinflation <- function(phi, a = 1, kappa = 0.5, cible = 2, r = 2, pi0 = 10, n = 60) {
  ecart <- (pi0 - cible) / (1 + kappa * a * phi)^(1:n)
  data.frame(t = 1:n, inflation = cible + ecart,
             taux = r + cible + (1 + phi) * ecart, activite = -a * phi * ecart)
}
print(round(head(desinflation(0.5), 4), 2))
cout <- sapply(c(0.5, 1, 2), function(p) sum(desinflation(p)$activite))
print(round(cout, 2))     # la perte totale ne dépend pas de phi
