import numpy as np

def sequential_detect(run_fn, mu0, sigma0,
                      upper_z=2.33, lower_z=-2.33,
                      max_k=100):

    qbers = []

    for k in range(1, max_k + 1):
        q = run_fn()
        qbers.append(q)

        avg_q = np.mean(qbers)

        if sigma0 == 0:
            return "NO_EVE", k

        z = (avg_q - mu0) / (sigma0 / np.sqrt(k))

        if z > upper_z:
            return "EVE", k
        if z < lower_z:
            return "NO_EVE", k

    return "UNDECIDED", max_k
