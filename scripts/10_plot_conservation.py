import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Read conservation scores
positions = []
scores = []

with open("results/conservation_scores.csv") as file:
    reader = csv.DictReader(file)

    for row in reader:
        positions.append(int(row["position"]))
        scores.append(float(row["conservation"]))

# Create conservation plot
plt.figure(figsize=(12, 4))
plt.plot(positions, scores, color="steelblue", linewidth=1.5)

# Highlight the CGPC active-site motif (positions 30-33)
plt.axvspan(30, 33, color="orange", alpha=0.25, label="CGPC motif")

plt.xlabel("H. pylori TrxA residue position")
plt.ylabel("Conservation score")
plt.title("Sequence Conservation of Bacterial TrxA")

plt.xlim(1, 106)
plt.ylim(0, 1.05)
plt.grid(alpha=0.3)
plt.legend()

plt.tight_layout()
plt.savefig("figures/trxa_conservation.png", dpi=300)

print("Saved: figures/trxa_conservation.png")
