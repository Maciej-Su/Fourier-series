import numpy as np
import matplotlib.pyplot as plt


def plot_wave(t, y, title, show_rms=True, show_T=True):
    plt.figure(figsize=(10, 5))

    plt.plot(t, y, linewidth=2, label="Waveform")

    if show_rms:
        rms = np.sqrt(np.mean(y ** 2))
        plt.axhline(rms, linestyle='--', label=f'RMS={rms:.2f}')

        t_rms = np.pi
        plt.axvline(t_rms, linestyle='--')
        plt.plot(t_rms, rms, 'o')

    if show_T:
        T = 0.5 * np.pi
        for k in range(0, 5):
            x = k * T / 2
            plt.axvline(x, linestyle=':', linewidth=0.8)


    plt.xlabel("t")
    plt.ylabel("Amplitude A")

    plt.xticks(
        np.linspace(0, 2 * np.pi, 9),
        ['0', 'T/4', 'T/2', 'T3/4', 'T', '5T/4', '3T/2', '7T/4', '2T']
    )

    plt.grid(True, linestyle='--', linewidth=0.5)
    plt.legend()

    ax = plt.gca()

    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    ax.spines['bottom'].set_position('zero')
    ax.spines['left'].set_position('zero')

    ax.spines['bottom'].set_linewidth(1.5)
    ax.spines['left'].set_linewidth(1.5)

    # x轴箭头
    ax.plot(1, 0, ">k", transform=ax.get_yaxis_transform(), clip_on=False)

    # y轴箭头
    ax.plot(0, 1, "^k", transform=ax.get_xaxis_transform(), clip_on=False)
    plt.title(title)
    plt.tight_layout()
    plt.show()