# Fourier Series Practice

This repository contains my practice on implementing Fourier series using Python.

## Overview

The goal of this work is to translate standard Fourier series expansions of typical waveforms into code and visualize their behavior.

Implemented waveforms include:

* Square wave
* Sawtooth wave
* Triangle wave
* Half-wave rectified sine
* Full-wave rectified sine

Each waveform is approximated using a finite number of harmonics.

---

## Structure

```
.
├── main.py        # Entry point
├── waves.py       # Fourier series implementations
├── plotter.py     # Visualization utilities
├── ex1.py - ex5.py # Individual experiments
```

---

## Key Ideas

* Fourier series represents a periodic signal as a sum of sinusoidal components
* Different waveforms have distinct harmonic structures:

  * Square wave → odd harmonics only
  * Sawtooth wave → all harmonics with alternating signs
  * Triangle wave → odd harmonics with (1/n^2) decay

This project focuses on expressing these mathematical forms programmatically.

---

## Usage

Run the main script:

```bash
python main.py
```

This will generate plots for different waveforms.

---

## Dependencies

* numpy
* matplotlib

Install with:

```bash
pip install numpy matplotlib
```

---

## Notes

This is a learning-oriented implementation focused on clarity rather than optimization.

---

## Reference

The Fourier series formulas are based on standard circuit theory materials.
