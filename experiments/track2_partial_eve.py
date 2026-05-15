import numpy as np
import matplotlib.pyplot as plt

from core.core import *
from attack.eve import *
from channel.noise import *
from metrics.metrics import *
from detection.threshold import detect


def run_bb84(n=100, p_eve=1.0, f_attack=1.0, p_noise=0.1):

    # Alice
    bits_A = generate_bits(n)
    bases_A = generate_bases(n)

    qubits = encode(bits_A, bases_A)

    # Eve
    qubits_after_eve, eve_measurements = eve_intercept(
        qubits,
        p_eve,
        f_attack
    )

    # Noise
    qubits_after_noise = apply_noise(
        qubits_after_eve,
        p_noise
    )

    # Bob
    bases_B = generate_bases(n)
    bits_B = measure(qubits_after_noise, bases_B)

    # Sifting
    key_A, key_B = sift_key(
        bits_A,
        bits_B,
        bases_A,
        bases_B
    )

    # Metrics
    qber = compute_qber(key_A, key_B)

    gain = eve_information_gain(
        bits_A,
        eve_measurements
    )

    return qber, gain


def experiment():
    f_values = np.linspace(0, 1, 10)
    runs = 300
    p_noise = 0.1

    qbers = []
    detects = []
    gains = []

    for f in f_values:
        q_list, d_list, g_list = [], [], []

        for _ in range(runs):
            q, g = run_bb84(f_attack=f, p_noise=p_noise)
            q_list.append(q)
            g_list.append(g)
            d_list.append(detect(q))

        qbers.append(np.mean(q_list))
        detects.append(np.mean(d_list))
        gains.append(np.mean(g_list))

        print(f"f={f:.2f} | QBER={np.mean(q_list):.3f} | "
              f"Detect={np.mean(d_list):.3f} | Gain={np.mean(g_list):.3f}")

    
    plt.figure(figsize=(8, 5))

    plt.plot(
        f_values,
        qbers,
        marker='o',
        linewidth=2,
        label="QBER"
    )

    plt.plot(
        f_values,
        detects,
        marker='s',
        linewidth=2,
        label="Detection Rate"
    )

    plt.plot(
        f_values,
        gains,
        marker='^',
        linewidth=2,
        label="Eve Information Gain"
    )

    plt.xlabel("Attack Fraction (f_attack)")
    plt.ylabel("Value")
    plt.title("Track 2 — Stealth vs Detection")
    plt.legend()
    plt.grid()

    
    plt.savefig(
        "results/plots/track2_partial_attack.png",
        dpi=300,
        bbox_inches='tight'
    )

    
    np.save(
        "results/data/track2_qber.npy",
        np.array(qbers)
    )

    np.save(
        "results/data/track2_detect.npy",
        np.array(detects)
    )

    np.save(
        "results/data/track2_gain.npy",
        np.array(gains)
    )

    plt.show()


if __name__ == "__main__":
    experiment()
