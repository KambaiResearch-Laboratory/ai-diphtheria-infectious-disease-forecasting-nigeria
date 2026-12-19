# SEIR model for diphtheria - teaching / starter version
import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt

# Parameters - replace with fitted values from your paper
beta = 0.3      # transmission rate
sigma = 0.2     # exposed -> infectious
gamma = 0.1     # recovery rate
mu = 0.01       # natural death / birth balance

def seir(y, t, beta, sigma, gamma, mu):
    S, E, I, R = y
    N = S + E + I + R
    dS = mu*N - beta*S*I/N - mu*S
    dE = beta*S*I/N - (sigma + mu)*E
    dI = sigma*E - (gamma + mu)*I
    dR = gamma*I - mu*R
    return [dS, dE, dI, dR]

# Initial population - example: 1 million, 10 infectious
y0 = [999990, 0, 10, 0]
t = np.linspace(0, 200, 200)

solution = odeint(seir, y0, t, args=(beta, sigma, gamma, mu))
S, E, I, R = solution.T

plt.plot(t, I, label='Infectious')
plt.xlabel('Days')
plt.ylabel('Infectious population')
plt.title('SEIR Model - Diphtheria (Illustrative)')
plt.legend()
plt.show()
