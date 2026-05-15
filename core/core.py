import numpy as np

def generate_bits(n):
    return np.random.randint(0, 2, n)

def generate_bases(n):
    return np.random.randint(0, 2, n)

def encode(bits, bases):
    return list(zip(bits, bases))

def measure(qubits, bases):
    measured = []
    for (bit, basis), b_basis in zip(qubits, bases):
        if basis == b_basis:
            measured.append(bit)
        else:
            measured.append(np.random.randint(0, 2))
    return np.array(measured)

def sift_key(bits_A, bits_B, bases_A, bases_B):
    mask = bases_A == bases_B
    return bits_A[mask], bits_B[mask]
