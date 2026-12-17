# Calculate amino acid conservation at each reference position.
# Input: MAFFT multiple sequence alignment in FASTA format.
# Output: CSV file with conservation scores and sequence coverage.
# Conservation = frequency of the most common amino acid.
# Columns containing gaps in the reference are skipped.

from Bio import AlignIO
import csv

alignment = AlignIO.read("data/processed/trxa_aligned.fasta", "fasta")

reference = str(alignment[0].seq)
reference_position = 0

with open("results/conservation_scores.csv", "w") as output:
    writer = csv.writer(output)

    writer.writerow([
        "position",
        "reference_aa",
        "most_common_aa",
        "conservation",
        "coverage"
    ])

    for i in range(len(reference)):

        # Skip alignment columns where reference has a gap
        if reference[i] == "-":
            continue

        reference_position += 1

        amino_acids = []

        for record in alignment:
            aa = record.seq[i]

            if aa in "ACDEFGHIKLMNPQRSTVWY":
                amino_acids.append(aa)

        if len(amino_acids) == 0:
            continue

        most_common = max(set(amino_acids), key=amino_acids.count)

        conservation = amino_acids.count(most_common) / len(amino_acids)
        coverage = len(amino_acids) / len(alignment)

        writer.writerow([
            reference_position,
            reference[i],
            most_common,
            round(conservation, 3),
            round(coverage, 3)
        ])

print("Saved: results/conservation_scores.csv")
print("Reference positions analyzed:", reference_position)
