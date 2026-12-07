#!/bin/bash
#SBATCH --job-name=trxa_mafft
#SBATCH --cpus-per-task=2
#SBATCH --mem=4G
#SBATCH --time=00:30:00
#SBATCH --output=results/mafft_%j.log

module load mafft/7.526

mafft --auto \
  data/processed/trxa_for_alignment.fasta \
  > data/processed/trxa_aligned.fasta
