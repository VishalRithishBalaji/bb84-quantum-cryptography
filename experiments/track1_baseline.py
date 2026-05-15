import numpy as np
import matplotlib.pyplot as plt

from core.core import *
from attack.eve import *
from channel.noise import *
from metrics.metrics import *


def run_bb84(n=100, p_eve=0.0, p_noise=0.0):

    # Alice
    bits_A = generate_bits(n)
    bases_A = generate_bases(n)

    qubits = encode(bits_A, bases_A)

    # Eve
    qubits_after_eve, eve_measurements = eve_intercept(
        qubits,
        p_eve=p_eve,
        f_attack=1.0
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

    # QBER
    qber = compute_qber(key_A, key_B)

    return qber

def baseline_experiment():
    p_eve_values = np.linspace(0, 1, 6)

    avg_qbers = []

    for p_eve in p_eve_values:
        qbers = []

        for _ in range(300):
            q = run_bb84(
                n=100,
                p_eve=p_eve,
                p_noise=0.1
            )

            qbers.append(q)

        avg = np.mean(qbers)
        avg_qbers.append(avg)

        print(f"p_eve={p_eve:.2f} | Avg QBER={avg:.3f}")

    plt.figure()
    plt.plot(p_eve_values, avg_qbers, marker='o')
    plt.xlabel("p_eve")
    plt.ylabel("Average QBER")
    plt.title("Track 1 Baseline")
    plt.grid()
    plt.savefig("results/plots/track1_qber.png")
    plt.show()


if __name__ == "__main__":
    baseline_experiment()
