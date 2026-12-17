# Purpose: Examine conservation of the CGPC active-site motif.
# Input: data/processed/trxa_aligned.fasta
# Output: results/motif_summary.tsv
# Extract residues corresponding to the reference CGPC motif from each sequence.

from Bio import AlignIO
import csv

alignment = AlignIO.read("data/processed/trxa_aligned.fasta", "fasta")

reference = str(alignment[0].seq).replace("-", "")
# Find the CGPC motif position in the ungapped reference sequence.
motif_start = reference.find("CGPC") + 1

print("Reference motif:", "CGPC")
print("Motif starts at position:", motif_start)

# Find alignment columns for the four motif residues
reference_aligned = str(alignment[0].seq)
positions = []
reference_position = 0

for i in range(len(reference_aligned)):
    if reference_aligned[i] != "-":
        reference_position += 1

        if motif_start <= reference_position < motif_start + 4:
            positions.append(i)

motif_counts = {}

with open("results/motif_summary.tsv", "w") as output:
    writer = csv.writer(output, delimiter="\t")
    writer.writerow(["accession", "motif"])
    # Extract the four corresponding residues from each aligned sequence.
    for record in alignment:
        motif = ""

        for i in positions:
            motif += record.seq[i]

        writer.writerow([record.id, motif])

        if motif not in motif_counts:
            motif_counts[motif] = 0

        motif_counts[motif] += 1

print("\nMotif frequencies:")
for motif, count in sorted(motif_counts.items(), key=lambda x: x[1], reverse=True):
    print(motif, count)

print("\nSaved: results/motif_summary.tsv")
