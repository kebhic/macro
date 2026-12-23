# IS-LM : deux équations linéaires, deux inconnues
islm <- function(G, m = 60) {
  A <- matrix(c(0.40, 10,      # IS :  0.40 Y + 10 i = 100 + G
                0.25, -10),    # LM :  0.25 Y - 10 i = m
              nrow = 2, byrow = TRUE)
  setNames(solve(A, c(100 + G, m)), c("Y", "i"))
}
print(round(rbind(depart = islm(100), relance = islm(120)), 3))
