# dna-sequence-analyzer for Cancer Genomics

A Python tool for analyzing DNA sequences with applications in cancer research.
Built as an introduction to bioinformatics programming.

## What It Does

Takes a DNA sequence and outputs:
- **GC Content** — relevant to gene stability and methylation in tumor cells
- **Nucleotide Frequency** — useful for identifying mutational patterns
- **Complement & Reverse Complement** — core to DNA replication and sequencing pipelines
- **RNA Transcript** — simulates cellular transcription (DNA → RNA)
- **Protein Sequence** — translates RNA into amino acids using the genetic code

## Example Output

Tested on a fragment of **TP53**, the most commonly mutated gene in human cancer:

==================================================
ANALYZING SEQUENCE: ATGGAGGAGCCGCAGTCAGATCCTAGCGTTGAATCTGAGGAGGAGCCG
Length: 48 bases
GC Content: 56.25%
Nucleotide Frequency: {‘A’: 8, ‘T’: 6, ‘G’: 18, ‘C’: 16}
Complement: TACCTCCTCGGCGTCAGTCTAGGATCGCAACTTAGACTCCTCCTCGGC
Reverse Complement: CGGCTCCTCCTCTAGTTCAAGCGATCCTAGACTGACGGCGCTCCTCCAT
RNA Transcript: AUGGAGGAGCCGCAGUCAGAUCCUAGCGUUGAAUCUCGAGGAGGAGCCG
Protein Sequence: Met-Glu-Glu-Pro-Gln-Ser-Asp-Pro-Ser-Val-Glu-Ser-Glu-Glu-Glu-Pro


## How to Run

1. Make sure Python is installed
2. Clone this repository
3. Run the script:

```bash
python dna_analyzer.py


Skills Demonstrated
Python · Bioinformatics · Genomics · String Manipulation · Dictionary Data Structures
Background
TP53 encodes the p53 protein, a critical tumor suppressor. Mutations in TP53 are found
in over 50% of human cancers, including pediatric brain tumors such as ependymomas.
