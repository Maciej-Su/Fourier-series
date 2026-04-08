import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 2*np.pi, 1000)

y = np.zeros_like(t)

for i in range(1, 6):
    n = 2 * i - 1
    den = n ** 2
    sign = (-1) ** (i + 1)

    # 不需要相位写法，直接用符号
    y += sign * np.sin(n * t) * (1 / den)

# 基波幅值 = 6√2（你设定的条件）
y = 6 * np.sqrt(2) * y

plt.plot(t, y)
plt.title('Triangle Wave (Fourier Approximation)')
plt.grid()
plt.show()