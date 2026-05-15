# BB84 Quantum Cryptography Simulation & Attack Analysis

A research-oriented simulation of the BB84 Quantum Key Distribution (QKD) protocol with statistical eavesdropping detection, adaptive detection strategies, and stealth attack analysis.

This project goes beyond a basic BB84 implementation.

It investigates a critical question:

> Can an attacker gain information while remaining statistically undetected?

---

# Project Goals

This project is divided into two major tracks:

---

# Track 1 — Build BB84 Correctly

Implemented a full BB84 simulation pipeline including:

- Random bit generation
- Random basis generation
- Qubit encoding/measurement simulation
- Key sifting
- Intercept-resend Eve attack
- Channel noise model
- QBER (Quantum Bit Error Rate) analysis
- Statistical attack detection

---

## Detection Systems Implemented

### 1. Threshold Detection

Simple rule-based detection:

```text
If QBER > threshold → possible attack
```

---

### 2. Hypothesis Testing (Z-Test)

Instead of fixed thresholds, the detector compares observed QBER against a statistical noise baseline.

This reduces false positives under noisy channels.

---

### 3. Sequential Detection (SPRT-style)

Adaptive stopping rule:

- detect attack early if evidence is strong
- stop early if channel appears normal
- continue sampling if uncertain

This significantly reduces detection latency.

---

# Track 2 — Break the Assumptions

Track 2 studies whether BB84 remains secure under more realistic attackers.

---

## Partial / Stealth Eve Attacks

Instead of attacking every qubit, Eve attacks only a fraction:

```text
f_attack ∈ [0,1]
```

Goal:
- gain information
- remain below detection threshold

---

## Biased Eve

Eve does not choose bases uniformly.

She biases basis selection to reduce disturbance and improve stealth.

---

## Core Research Question

This project studies the tradeoff between:

- Eve information gain
- QBER increase
- Detection probability

---

# Key Experimental Findings

The system demonstrates:

- QBER rises with attack strength
- Detection becomes easier at large attacks
- Small attacks can leak information while remaining difficult to detect

This creates a stealth region where:
- Eve gains partial information
- detector reliability remains weak

---

# Concepts Explored

- BB84 Quantum Key Distribution
- Quantum measurement disturbance
- Quantum Bit Error Rate (QBER)
- Statistical detection theory
- False positives / false negatives
- Sequential hypothesis testing
- Stealth attack analysis
- Security vs detection tradeoffs

---

# Project Structure

```text
bb84_project/
│
├── core/
│   ├── core.py
│
├── attack/
│   ├── eve.py
│
├── channel/
│   ├── noise.py
│
├── metrics/
│   ├── metrics.py
│
├── detection/
│   ├── threshold.py
│   ├── hypothesis.py
│   ├── sequential.py
│
├── experiments/
│   ├── track1_baseline.py
│   ├── track2_partial_eve.py
│
├── utils/
│   ├── plotting.py
│   ├── config.py
│   ├── setup.py
│
├── results/
│   ├── plots/
│   ├── data/
│
├── reports/
│   ├── track1_report.md
│   ├── track2_report.md
│
├── main.py
├── requirements.txt
└── README.md
```

---

# Installation

Clone the repository:

```bash
git clone <your_repo_url>
cd bb84_project
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Running the Project

Run all experiments:

```bash
python main.py
```

Generated outputs:
- plots saved in `results/plots/`
- raw data saved in `results/data/`

---

# Example Outputs

The project generates:

- QBER vs Eve probability
- Detection rate vs attack fraction
- Stealth attack analysis
- Sequential detection performance

---

# Experimental Pipeline

## Baseline BB84

```text
Alice → Quantum Channel → Bob
                 ↑
                Eve
```

---

## Detection Pipeline

```text
QBER → Statistical Analysis → Attack Decision
```

---

# Important Insight

A low QBER does NOT necessarily imply security.

This project demonstrates that:
- attackers can leak information gradually
- statistical detection has limits
- stealth attacks can exist below detection thresholds

---

# Future Work

Possible extensions:

- imperfect detectors
- side-channel leakage
- anomaly detection without known attack model
- adaptive adversaries
- realistic quantum channel simulation
- machine learning based detection

---

# Technologies Used

- Python
- NumPy
- Matplotlib

---

# Disclaimer

This project is a classical simulation inspired by BB84 concepts.

It is NOT a physical quantum hardware implementation.

The focus is:
- protocol behavior
- attack modeling
- statistical detection analysis

---

# Author

Vishal

---

# Why This Project Matters

Most BB84 tutorials stop at:

> “QBER increases when Eve exists.”

This project explores:
- how attackers evade detection
- where statistical detection fails
- the tradeoff between security and stealth

That moves the project closer to:
- research-style analysis
- realistic adversarial modeling
- experimental cryptography systems