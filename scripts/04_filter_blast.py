# Purpose: Select TrxA homolog candidates using BLAST filtering criteria.
# Input: results/blast_results.tsv
# Output: data/processed/selected_hits.tsv
# Keep up to 100 candidates with E-value <= 1e-5 and query coverage >= 80%.
# Retain only the first qualifying hit for each organism label.

selected = []
species = []

with open("results/blast_results.tsv") as file:
    for line in file:
        columns = line.strip().split("\t")

        accession = columns[1]
        qstart = int(columns[4])
        qend = int(columns[5])
        evalue = float(columns[8])
        title = columns[10]
# Calculate how much of the 106-aa reference is covered by the BLAST hit.
        coverage = (qend - qstart + 1) / 106

        if "[" not in title or "]" not in title:
            continue

        organism = title.split("[")[-1].split("]")[0]

        if evalue <= 1e-5 and coverage >= 0.8:
            # Keep only one candidate for each organism label.
            if organism not in species:
                species.append(organism)
                selected.append((accession, organism, coverage, evalue))

        if len(selected) == 100:
            break

with open("data/processed/selected_hits.tsv", "w") as output:
    output.write("accession\torganism\tcoverage\tevalue\n")

    for accession, organism, coverage, evalue in selected:
        output.write(
            f"{accession}\t{organism}\t{coverage:.3f}\t{evalue}\n"
        )

print("Selected homolog candidates:", len(selected))
print("Output: data/processed/selected_hits.tsv")
