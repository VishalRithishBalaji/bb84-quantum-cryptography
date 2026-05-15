import numpy as np

def eve_intercept(qubits, p_eve=1.0, f_attack=1.0):

    n = len(qubits)

    attacked_indices = set(
        np.random.choice(
            n,
            size=int(f_attack * n),
            replace=False
        )
    )

    new_qubits = []

    eve_measurements = {}

    for i, (bit, basis) in enumerate(qubits):

        if i in attacked_indices and np.random.rand() < p_eve:

            eve_basis = 0 if np.random.rand() < 0.7 else 1

            if eve_basis == basis:
                measured_bit = bit
            else:
                measured_bit = np.random.randint(0, 2)

            eve_measurements[i] = measured_bit

            new_qubits.append((measured_bit, eve_basis))

        else:
            new_qubits.append((bit, basis))

    return new_qubits, eve_measurements
