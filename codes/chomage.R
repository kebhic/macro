# Le chômage comme niveau d'un bassin
flux <- function(s, f, u0, n = 24) {
  u <- numeric(n + 1); u[1] <- u0
  for (t in 1:n) u[t + 1] <- u[t] + s * (1 - u[t]) - f * u[t]
  u
}
print(c(avant = 0.02 / 0.20, apres = 0.02 / 0.10))     # taux d'équilibre
print(round(100 * flux(0.02, 0.08, 0.10)[1:5], 2))     # mois 0 à 4
print(round(log(0.5) / log(1 - 0.10), 1))              # demi-vie, en mois
