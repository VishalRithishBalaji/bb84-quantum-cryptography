# Track 1 — BB84 Detection Under Noise

## Objective

Study the effectiveness of detecting eavesdropping
under noisy channel conditions.

---

## Method

Implemented:
- BB84 simulation
- Intercept-resend Eve
- Noise model
- QBER analysis
- Threshold detection
- Hypothesis testing
- Sequential detection

---

## Key Findings

1. QBER increases with both noise and Eve.

2. Fixed thresholds create tradeoffs:
   - low threshold → false positives
   - high threshold → false negatives

3. Hypothesis testing controls false positives.

4. Increasing k improves detection
   but increases latency.

5. Sequential testing reduces average sample usage.

---

## Conclusion

BB84 detection is fundamentally statistical
under realistic noise conditions.