import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 2*np.pi, 1000)

y = np.zeros_like(t)
for i in range(1, 6):
    n = 2 * i - 1
    y += np.sin(n * t) * (1/n)

y = 6 * np.sqrt(2) * y

plt.plot(t, y)
plt.title('First Harmonic Only')
plt.grid()
plt.show()

