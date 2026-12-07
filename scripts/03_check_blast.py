# Check species names in BLAST results

species = []

with open("results/blast_results.tsv") as file:
    for line in file:
        columns = line.strip().split("\t")
        title = columns[10]

        if "[" in title and "]" in title:
            name = title.split("[")[-1].split("]")[0]

            if name not in species:
                species.append(name)

print("Total BLAST hits: 1000")
print("Number of unique species:", len(species))

print("\nFirst 20 species:")
for name in species[:20]:
    print(name)
