import numpy as np
from waves import *
from plotter import plot_wave

t = np.linspace(0, 2*np.pi, 1000)
N = 100
A = 12*np.sqrt(2)

y1 = square_wave(t, N)
plot_wave(t, y1, "Square Wave")

y2 = sawtooth_wave(t, N)
plot_wave(t, y2, "Sawtooth Wave")

y3 = triangle_wave(t, N)
plot_wave(t, y3, "Triangle Wave")

y4 = half_wave(t, N, A)
plot_wave(t, y4, "Half Wave")

y5 = full_wave(t, N, A)
plot_wave(t, y5, "Full Wave")