"""Analyse both earthquake records and plot the diagnostics for record A."""

from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd
from scipy.signal import find_peaks, spectrogram

matplotlib.use("Agg")
import matplotlib.pyplot as plt

CHANNELS = ("Z", "N", "E")
INPUTS = (Path("data/seismogram_A.csv"), Path("data/seismogram_B.csv"))
RESULTS = Path("results")
V_P = 6.2  # km/s
V_S = 3.6  # km/s
KM_PER_SECOND_OF_DELAY = 1 / (1 / V_S - 1 / V_P)
LOW_HZ = 0.5
HIGH_HZ = 10.0


def bandpass(x, fs, a, b):
    """Keep FFT bins from a to b Hz on both sides of zero."""
    spectrum = np.fft.fft(x)
    frequency = np.abs(np.fft.fftfreq(x.size, d=1 / fs))
    spectrum[(frequency < a) | (frequency > b)] = 0
    return np.fft.ifft(spectrum).real


def envelope(x, fs, seconds):
    samples = max(1, round(seconds * fs))
    return np.convolve(np.abs(x), np.ones(samples) / samples, mode="same")


def first_crossing(time, env, fraction, eligible, wave):
    crossings = np.flatnonzero(eligible & (env > fraction * env.max()))
    if crossings.size == 0:
        raise ValueError(f"No {wave}-wave threshold crossing found")
    return time[crossings[0]]


def read_record(csv_file):
    data = pd.read_csv(csv_file)
    data.columns = data.columns.str.strip().str.replace(" ", "_", regex=False)
    time = data["time_s"].to_numpy()
    raw = {channel: data[channel].to_numpy() for channel in CHANNELS}
    return time, raw, 1 / (time[1] - time[0])


def measure(csv_file, time, raw, fs, z_env, horizontal_env):
    t_p = first_crossing(time, z_env, 0.05, True, "P")
    t_s = first_crossing(time, horizontal_env, 0.10, time > t_p + 2, "S")
    peaks, _ = find_peaks(horizontal_env)
    if peaks.size == 0:
        raise ValueError("No horizontal envelope peak found")
    peak_time = time[peaks[np.argmax(horizontal_env[peaks])]]

    distance = (t_s - t_p) * KM_PER_SECOND_OF_DELAY
    pgv = 100 * np.hypot(raw["N"], raw["E"]).max()  # m/s to cm/s
    magnitude = (np.log10(pgv) + np.log10(distance) + 1.0) / 0.55
    z = raw["Z"]
    return {
        "record": Path(csv_file).stem,
        "sample_rate_hz": fs,
        "fft_roundtrip_ok": np.allclose(np.fft.ifft(np.fft.fft(z)).real, z),
        "tP_s": t_p,
        "tS_s": t_s,
        "horizontal_peak_s": peak_time,
        "distance_km": distance,
        "distance_uncertainty_km": KM_PER_SECOND_OF_DELAY,
        "origin_s": t_p - distance / V_P,
        "PGV_cm_s": pgv,
        "magnitude": magnitude,
    }


def analyse(csv_file):
    """Return the measurements and plot inputs for one record."""
    time, raw, fs = read_record(csv_file)
    clean = {ch: bandpass(raw[ch], fs, LOW_HZ, HIGH_HZ) for ch in CHANNELS}
    z_env = envelope(clean["Z"], fs, 0.5)
    horizontal_env = envelope(np.hypot(clean["N"], clean["E"]), fs, 0.5)
    values = measure(csv_file, time, raw, fs, z_env, horizontal_env)
    return values, time, raw, clean, z_env, horizontal_env


def save(fig, name):
    fig.tight_layout()
    fig.savefig(RESULTS / name, dpi=150)
    plt.close(fig)


def plot_channels(time, traces, name, title, limits=None, arrivals=None):
    fig, axes = plt.subplots(3, 1, sharex=True, figsize=(10, 6))
    for ax, ch in zip(axes, CHANNELS):
        ax.plot(time, traces[ch] * 1000, lw=0.8)
        ax.set_ylabel(f"{ch} (mm/s)")
        if arrivals:
            t_p, t_s, peak_time = arrivals
            ax.axvline(t_p, color="tab:green", ls="--", label="P arrival")
            ax.axvline(t_s, color="tab:red", ls="--", label="S arrival")
            ax.axvline(peak_time, color="tab:purple", ls=":", label="Horizontal peak")
    if limits:
        axes[-1].set_xlim(*limits)
    if arrivals:
        axes[0].legend(loc="upper right")
    axes[-1].set_xlabel("Time (s)")
    fig.suptitle(title)
    save(fig, name)


def fft_amplitude(x, fs):
    return np.fft.fftfreq(x.size, d=1 / fs), 2 * np.abs(np.fft.fft(x)) / x.size


def plot_spectra(z, quiet, fs):
    frequency, amplitude = fft_amplitude(z, fs)
    order = np.argsort(frequency)
    fig, axes = plt.subplots(2, 1, figsize=(10, 6))
    axes[0].plot(amplitude)
    axes[0].set_xlabel("FFT index")
    axes[1].plot(frequency[order], amplitude[order])
    axes[1].set_xlabel("Frequency (Hz)")
    for ax in axes:
        ax.set_ylabel("Amplitude (m/s)")
    fig.suptitle("FFT of raw Z")
    save(fig, "03_fft.png")

    fig, ax = plt.subplots(figsize=(10, 4))
    for signal, label in ((quiet, "First 60 s"), (z, "Whole record")):
        frequency, amplitude = fft_amplitude(signal, fs)
        positive = frequency > 0
        ax.loglog(frequency[positive], amplitude[positive], lw=0.9, label=label)
    for cutoff in (LOW_HZ, HIGH_HZ):
        ax.axvline(cutoff, color="0.5", ls="--")
    ax.set(xlabel="Frequency (Hz)", ylabel="Amplitude (m/s)", title="Quiet and full Z spectra")
    ax.legend()
    save(fig, "04_noise_spectrum.png")


def plot_removed(time, z, clean_z):
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(time, 1000 * (z - clean_z), lw=0.8)
    ax.set(xlabel="Time (s)", ylabel="Velocity (mm/s)", title="Z motion removed by the band-pass")
    save(fig, "05_removed.png")


def plot_envelopes(time, clean_z, z_env, horizontal_env, fs):
    fig, axes = plt.subplots(2, 1, sharex=True, figsize=(10, 6))
    axes[0].plot(time, 1000 * envelope(clean_z, fs, 0.05), label="0.05 s", alpha=0.65)
    axes[0].plot(time, 1000 * z_env, label="0.5 s")
    axes[0].plot(time, 1000 * envelope(clean_z, fs, 5), label="5 s")
    axes[0].set_ylabel("Z envelope (mm/s)")
    axes[0].legend()
    axes[1].plot(time, 1000 * horizontal_env, color="tab:orange", label="0.5 s")
    axes[1].set(xlabel="Time (s)", ylabel="Horizontal envelope (mm/s)")
    axes[1].legend()
    save(fig, "06_envelopes.png")


def plot_spectrogram(time, z, fs, t_p, t_s):
    frequency, segment_time, power = spectrogram(z, fs=fs, nperseg=256)
    band = frequency <= 10
    db = 10 * np.log10(np.maximum(power[band], np.finfo(float).tiny))
    fig, ax = plt.subplots(figsize=(10, 4.5))
    mesh = ax.pcolormesh(time[0] + segment_time, frequency[band], db,
                         shading="auto", cmap="magma")
    ax.axvline(t_p, color="white", ls="--", lw=1, label="P arrival")
    ax.axvline(t_s, color="cyan", ls="--", lw=1, label="S arrival")
    ax.set(xlabel="Time (s)", ylabel="Frequency (Hz)", ylim=(0, 10), title="Raw Z spectrogram")
    ax.legend()
    fig.colorbar(mesh, ax=ax, label="Power spectral density (dB)")
    save(fig, "08_spectrogram.png")


def plot_record_a(values, time, raw, clean, z_env, horizontal_env):
    fs = values["sample_rate_hz"]
    z = raw["Z"]
    first_minute = time < time[0] + 60
    plot_channels(time, raw, "01_record.png", "Raw seismogram A")
    plot_channels(time[first_minute], {ch: raw[ch][first_minute] for ch in CHANNELS},
                  "02_quiet_zoom.png", "First 60 seconds", limits=(time[0], time[0] + 60))
    plot_spectra(z, z[first_minute], fs)
    plot_removed(time, z, clean["Z"])
    plot_envelopes(time, clean["Z"], z_env, horizontal_env, fs)
    arrivals = (values["tP_s"], values["tS_s"], values["horizontal_peak_s"])
    plot_channels(time, raw, "07_arrivals.png", "P and S arrivals on seismogram A", arrivals=arrivals)
    plot_spectrogram(time, z, fs, values["tP_s"], values["tS_s"])


def main():
    RESULTS.mkdir(exist_ok=True)
    record_a = analyse(INPUTS[0])
    record_b = analyse(INPUTS[1])
    plot_record_a(*record_a)
    pd.DataFrame([record_a[0], record_b[0]]).to_csv(RESULTS / "events.csv", index=False)


if __name__ == "__main__":
    main()
