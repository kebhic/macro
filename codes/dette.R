# Dette publique en % du PIB
dette <- function(r, g, s, d0 = 60, n = 20) {
  d <- numeric(n + 1); d[1] <- d0
  for (t in 1:n) d[t + 1] <- (1 + r) / (1 + g) * d[t] - s
  d
}
stable <- function(r, g, d0 = 60) (r - g) / (1 + g) * d0
print(round(stable(0.05, 0.03), 3))                  # excédent qui stabilise
print(round(dette(0.05, 0.03, 0)[c(2, 11, 21)], 2))   # sans effort
print(round(dette(0.02, 0.04, 0)[c(2, 11, 21)], 2))   # croissance > taux
