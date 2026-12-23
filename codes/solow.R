# Le modèle de Solow, alpha = 1/3
stationnaire <- function(s, usure = 0.06, alpha = 1/3) {
  k <- (s / usure)^(1 / (1 - alpha))
  c(k = k, y = k^alpha, c = (1 - s) * k^alpha)
}
print(round(rbind("s = 0.24" = stationnaire(0.24), "s = 1/3" = stationnaire(1/3)), 3))
k <- 1
for (t in 1:3) k <- c(k, tail(k, 1) + 0.24 * tail(k, 1)^(1/3) - 0.06 * tail(k, 1))
print(round(k, 4))
print(round(log(2) / ((1 - 1/3) * 0.06), 1))   # demi-vie de l'écart, en années
