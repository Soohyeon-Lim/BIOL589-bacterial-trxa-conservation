# Purpose: Check protein sequence lengths, duplicates, and CXXC motifs.
# Input: data/processed/selected_trxa.fasta
# Output: data/processed/unique_trxa.fasta
# Remove identical amino acid sequences before multiple sequence alignment.

from Bio import SeqIO

sequences = list(SeqIO.parse("data/processed/selected_trxa.fasta", "fasta"))

unique = []
seen = []

for record in sequences:
    seq = str(record.seq)
    # Keep the first occurrence of each unique amino acid sequence.
    if seq not in seen:
        seen.append(seq)
        unique.append(record)

print("Total sequences:", len(sequences))
print("Unique sequences:", len(unique))
print("Duplicate sequences:", len(sequences) - len(unique))

print("\nSequence lengths:")
for record in unique:
    print(record.id, len(record.seq))

print("\nCXXC motifs:")
for record in unique:
    seq = str(record.seq)
    motifs = []
    # Search for four-residue motifs with cysteine at both ends (CXXC).
    for i in range(len(seq) - 3):
        if seq[i] == "C" and seq[i + 3] == "C":
            motifs.append(seq[i:i + 4])

    print(record.id, motifs)

SeqIO.write(unique, "data/processed/unique_trxa.fasta", "fasta")

print("\nSaved: data/processed/unique_trxa.fasta")
