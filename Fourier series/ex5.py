import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 2 * np.pi, 1000)

A = 9 * np.sqrt(2) * np.pi / 2

y = np.zeros_like(t)
#  DC
y += 2 *A /  np.pi

for i in range(1, 6):
    y += (-4 * A / np.pi) * (1/(4 * i ** 2 - 1)) * np.cos(2 * i * t)

plt.plot(t, y)
plt.title('Full-wave Rectified (Fourier)')
plt.xlabel('t')
plt.ylabel('y')
plt.grid()
plt.show()