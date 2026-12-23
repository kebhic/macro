# L'oscillateur : multiplicateur et accélérateur
oscille <- function(alpha, beta, G = 1, n = 9) {
  Y <- c(0, 0, rep(NA, n))
  for (t in 3:(n + 2)) {
    Y[t] <- G + alpha * (1 + beta) * Y[t - 1] - alpha * beta * Y[t - 2]
  }
  Y[-(1:2)]
}
print(oscille(0.5, 1))
racines <- polyroot(c(0.5, -1, 1))   # z^2 - z + 0.5 = 0
print(round(Mod(racines), 4))        # module inférieur à 1 : amorti
