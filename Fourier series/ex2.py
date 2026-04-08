import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 2*np.pi, 1000)

y = np.zeros_like(t)

for i in range(1, 555):
    n = i
    sign = (-1) ** (n + 1)
    if sign == 1:
        y += np.sin(n * t) * (1/n)
    else:
        y += np.sin(n * t + np.pi) * (1 / n)


y = 6 * np.sqrt(2) * y

plt.plot(t, y)
plt.title('Sawtooth Wave (Fourier Approximation)')
plt.grid()
plt.show()