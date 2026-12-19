# SEIR model for diphtheria in R - teaching / starter version
library(deSolve)

seir <- function(time, state, parameters) {
  with(as.list(c(state, parameters)), {
    N <- S + E + I + R
    dS <- mu*N - beta*S*I/N - mu*S
    dE <- beta*S*I/N - (sigma + mu)*E
    dI <- sigma*E - (gamma + mu)*I
    dR <- gamma*I - mu*R
    list(c(dS, dE, dI, dR))
  })
}

parameters <- c(beta=0.3, sigma=0.2, gamma=0.1, mu=0.01)
state <- c(S=999990, E=0, I=10, R=0)
times <- seq(0, 200, by=1)

out <- ode(y=state, times=times, func=seir, parms=parameters)
plot(out[,"time"], out[,"I"], type="l",
     xlab="Days", ylab="Infectious",
     main="SEIR Model - Diphtheria (Illustrative)")
