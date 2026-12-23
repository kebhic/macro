# Ramsey : trouver la consommation de départ par dichotomie
rho <- 0.04; delta <- 0.06; theta <- 1
k_et <- (0.5 / (rho + delta))^2; c_et <- sqrt(k_et) - delta * k_et
print(c(k = k_et, c = c_et))
J <- matrix(c(rho, c_et * (-0.25 * k_et^-1.5) / theta, -1, 0), 2)
print(round(eigen(J)$values, 4))             # un signe de chaque : point selle
issue <- function(c0, k0 = 9, h = 0.02) {    # 1 : k s'épuise, -1 : c recule
  k <- k0; x <- c0
  repeat {
    dk <- sqrt(k) - x - delta * k
    dc <- x * (0.5 / sqrt(k) - delta - rho) / theta
    if (dk < 0) return(1)
    if (dc < 0) return(-1)
    k <- k + h * dk; x <- x + h * dc
  }
}
bas <- 0.1; haut <- 2.4
for (n in 1:40) { m <- (bas + haut) / 2; if (issue(m) > 0) haut <- m else bas <- m }
print(round(m, 3))
