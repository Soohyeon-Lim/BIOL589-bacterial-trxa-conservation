from Bio import SeqIO

# Load reference and homolog sequences
reference = SeqIO.read("data/raw/trxA_native.fasta", "fasta")
homologs = list(SeqIO.parse("data/processed/unique_trxa.fasta", "fasta"))

# Rename reference
reference.id = "Hp_TrxA_reference"
reference.description = ""

# Add reference first
sequences = [reference]
seen = [str(reference.seq)]

# Add homologs without duplicate sequences
for record in homologs:
    seq = str(record.seq)

    if seq not in seen:
        seen.append(seq)
        sequences.append(record)

# Save FASTA for MAFFT
SeqIO.write(sequences, "data/processed/trxa_for_alignment.fasta", "fasta")

print("Reference: 1")
print("Homologs:", len(sequences) - 1)
print("Total sequences:", len(sequences))
