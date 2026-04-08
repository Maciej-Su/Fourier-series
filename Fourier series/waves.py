import numpy as np


def square_wave(t, N):
    y = np.zeros_like(t)
    for k in range(1, N + 1):
        n = 2 * k - 1
        y += (1 / n) * np.sin(n * t)
    return 6 * np.sqrt(2) * y


def sawtooth_wave(t, N):
    y = np.zeros_like(t)
    for n in range(1, N + 1):
        y += ((-1) ** (n + 1)) * (1 / n) * np.sin(n * t)
    return 3 * np.sqrt(2) * y


def triangle_wave(t, N):
    y = np.zeros_like(t)
    for k in range(1, N + 1):
        n = 2 * k - 1
        y += ((-1) ** (k - 1)) * (1 / (n ** 2)) * np.sin(n * t)
    return 6 * np.sqrt(2) * y


def half_wave(t, N, A):
    y = np.zeros_like(t)
    y += A / np.pi
    y += (A / 2) * np.sin(t)

    for n in range(2, N, 2):
        y += (-2 * A / np.pi) * (1 / (n ** 2 - 1)) * np.cos(n * t)
    return y


def full_wave(t, N, A):
    y = np.zeros_like(t)
    y += 2 * A / np.pi

    for n in range(1, N):
        y -= (4 * A / np.pi) * (1 / (4 * n ** 2 - 1)) * np.cos(2 * n * t)
    return y