#!/bin/bash
#SBATCH --job-name=trxa_blast
#SBATCH --cpus-per-task=4
#SBATCH --mem=16G
#SBATCH --time=04:00:00
#SBATCH --output=results/blast_%j.log

module load blast_wise

blastp \
  -query data/raw/trxA_native.fasta \
  -db /data/lab/wisecaver/comp_toolkit/dbs/refseq_protein \
  -evalue 1e-5 \
  -max_target_seqs 1000 \
  -num_threads 4 \
  -outfmt "6 qseqid sseqid pident length qstart qend sstart send evalue bitscore stitle" \
  -out results/blast_results.tsv
