from Bio import SeqIO

# Read FASTA files
native = SeqIO.read("data/raw/trxA_native.fasta", "fasta")
pdb = SeqIO.read("data/raw/6BKV.fasta", "fasta")

seq1 = str(native.seq)
seq2 = str(pdb.seq)

# Remove N-terminal tag
seq2 = seq2[8:]

# Compare sequence lengths
print("Native length:", len(seq1))
print("PDB length:", len(seq2))

# Find different amino acids
for i in range(min(len(seq1), len(seq2))):
    if seq1[i] != seq2[i]:
        print("Position:", i + 1, "NCBI:", seq1[i], "PDB:", seq2[i])
