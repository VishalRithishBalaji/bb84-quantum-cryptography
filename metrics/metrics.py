import numpy as np

def compute_qber(key_A, key_B):
    if len(key_A) == 0:
        return 0
    return np.sum(key_A != key_B) / len(key_A)

def eve_information_gain(bits_A, eve_measurements):

    if len(eve_measurements) == 0:
        return 0

    correct = 0

    for idx, eve_bit in eve_measurements.items():

        if bits_A[idx] == eve_bit:
            correct += 1

    return correct / len(eve_measurements)
