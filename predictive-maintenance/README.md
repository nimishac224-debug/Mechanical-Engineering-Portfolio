# Bearing fault classification
Synthetic vibration signals, not measured bearing data. Four classes: healthy, imbalance, misalignment and impulsive fault. Features are RMS, peak, kurtosis proxy and spectral amplitudes. Random forest evaluated on held-out synthetic signals: 94% accuracy. Run `python build.py` from the repository root to generate the confusion matrix. Real-world validation remains necessary.
Interview: explain FFT, RMS, train/test separation and synthetic-to-real limitations.
