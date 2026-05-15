import numpy as np

def detect(avg_qber, mu0, sigma0, k, z_threshold=1.645):
    if sigma0 == 0:
        return False

    z = (avg_qber - mu0) / (sigma0 / np.sqrt(k))
    return z > z_threshold
