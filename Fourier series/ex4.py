import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 4 * np.pi, 1000)

A = 12 * np.sqrt(2)

y = np.zeros_like(t)
#  DC
y += A / 2 * np.sin(t)

for i in range(2, 10, 2):
    y += (-2 * A / np.pi) * (1/(i ** 2 - 1)) * np.cos(i * t)

plt.plot(t, y)
plt.title('Half -wave Rectified (Fourier)')
plt.xlabel('t')
plt.ylabel('y')
plt.grid()
plt.show()