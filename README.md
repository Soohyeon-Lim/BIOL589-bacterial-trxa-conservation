# Sequence Conservation Analysis of Bacterial Thioredoxin A (TrxA)

## Purpose

This project investigates amino acid sequence conservation in bacterial thioredoxin A (TrxA) homologs using *Helicobacter pylori* TrxA as the reference protein.

The analysis aims to identify conserved residues and evaluate conservation of the CGPC active-site motif, which is important for thioredoxin redox activity.

## Setup

The analysis was performed on the Washington State University Kamiak HPC cluster.

Required software:
- Python 3 with Biopython and Matplotlib
- NCBI BLAST+
- MAFFT
- SLURM

Kamiak modules:

```bash
module load conda-env/env.bio-py3.14.6
module load blast_wise
module load mafft/7.526
```
The `conda-env/env.bio-py3.14.6` module includes Python and Biopython (`SeqIO` for FASTA file handling). Python scripts can be run directly from the command line.

The BLAST search uses the locally available RefSeq protein database:
`/data/lab/wisecaver/comp_toolkit/dbs/refseq_protein`

Users running this project elsewhere must provide their own BLAST protein database and update the database path in `scripts/02_run_blast.sh`.

The project contains four main folders:
- `scripts/`: Python and SLURM scripts.
- `data/`: Input sequences and intermediate files.
- `results/`: Analysis results.
- `figures/`: Generated plots.

Run all commands from the project root directory (the folder containing these four directories), not from `scripts/`.


## Input

- `data/raw/trxA_native.fasta`: Native *H. pylori* TrxA reference sequence (AAD07874.1; 106 amino acids).
- `data/raw/6BKV.fasta`: Protein sequence obtained from PDB entry 6BKV.
- RefSeq protein database: Source of homolog candidates.

## Usage

Run the following commands from the project root directory.

### 1. Check reference sequences

```bash
python scripts/01_check_reference.py
```

### 2. Search for homologs using BLASTp

```bash
sbatch scripts/02_run_blast.sh
```

Wait until the SLURM job completes before proceeding.

### 3. Inspect and filter BLAST results

```bash
python scripts/03_check_blast.py
python scripts/04_filter_blast.py
```
The filtering criteria were:
- E-value <= 1e-5
- Query coverage >= 80%
- One candidate per organism label
- Maximum of 100 homolog candidates
Candidates were selected in BLAST result order.

### 4. Retrieve protein sequences

```bash
cut -f1 data/processed/selected_hits.tsv | tail -n +2 > data/processed/accessions.txt

blastdbcmd \
  -db /data/lab/wisecaver/comp_toolkit/dbs/refseq_protein \
  -entry_batch data/processed/accessions.txt \
  -outfmt "%f" \
  -out data/processed/selected_trxa.fasta
```

### 5. Perform sequence QC

```bash
python scripts/05_sequence_qc.py
```

### 6. Prepare and run multiple sequence alignment

```bash
python scripts/06_prepare_alignment.py
sbatch scripts/07_run_mafft.sh
```

Wait until the alignment job completes.

### 7. Calculate conservation and analyze the active-site motif

```bash
python scripts/08_calculate_conservation.py
python scripts/09_analyze_motif.py
```

### 8. Generate conservation plot

```bash
python scripts/10_plot_conservation.py
```

## Output

The BLAST search returned 1,000 hits. After applying the filtering criteria and selecting one candidate per organism label, 100 homolog candidates were retained.

All 100 selected sequences were unique. After adding the reference sequence and removing an identical sequence, the final alignment contained 100 sequences and 122 alignment columns.

Conservation was calculated for all 106 positions of the *H. pylori* TrxA reference.

The CGPC active-site motif (reference positions 30–33) was conserved in all 100 aligned sequences.

Main output files:

- `results/blast_results.tsv`: BLASTp search results.
- `data/processed/selected_hits.tsv`: Selected homolog candidates.
- `data/processed/unique_trxa.fasta`: Deduplicated protein sequences.
- `data/processed/trxa_aligned.fasta`: MAFFT alignment.
- `results/conservation_scores.csv`: Position-wise conservation scores and coverage.
- `results/motif_summary.tsv`: Active-site motif sequences.
- `figures/trxa_conservation.png`: Conservation plot.

![TrxA conservation plot](figures/trxa_conservation.png)


- Limitation:
The selected sequences are enriched for proteins closely related to H. pylori TrxA. Therefore, the results may not represent the full diversity of bacterial TrxA proteins.

