# main.py

from experiments.track1_baseline import baseline_experiment
from experiments.track2_partial_eve import experiment as partial_attack_experiment


def print_banner(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60 + "\n")


def main():
    print_banner("TRACK 1 — BASELINE BB84")

    baseline_experiment()

    print_banner("TRACK 2 — PARTIAL / STEALTH EVE")

    partial_attack_experiment()

    print("\nAll experiments completed.")
    print("Check:")
    print(" - results/plots/")
    print(" - results/data/")
    print(" - reports/")


if __name__ == "__main__":
    main()
