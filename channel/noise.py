import numpy as np

def apply_noise(qubits, p_noise=0.0):
    noisy = []

    for bit, basis in qubits:
        if np.random.rand() < p_noise:
            bit = 1 - bit
        noisy.append((bit, basis))

    return noisy
