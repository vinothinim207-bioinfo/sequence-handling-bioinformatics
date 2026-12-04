# DNA Sequence Handling & GC Content Analysis

A Python script that parses FASTA sequence files from NCBI and calculates sequence length, nucleotide composition (A, T, G, C counts and percentages), and GC content.

## Files in This Repository
* `sequence_analysis.py` — Reusable Python script that parses single or multi-sequence FASTA files.
* `sequence.fasta.txt` — Public FASTA sequence dataset (*Human alpha-type insulin* gene, `M10039.1`) downloaded from NCBI.
* `output.txt` — Generated analysis output showing sequence length (`3,943 bp`), base composition, and GC content (`68.30%`).

## How to Run
1. Run with the default dataset:
   ```bash
   python sequence_analysis.py
   ```
2. Run on any custom FASTA file:
   ```bash
   python sequence_analysis.py your_file.fasta
   ```

---
*Created by Vinothini M as part of the UpStartInterns Bioinformatics Internship.*
