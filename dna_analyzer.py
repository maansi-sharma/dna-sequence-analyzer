# DNA Sequence Analyzer for Cancer Genomics
# Analyzes basic properties of DNA sequences used in cancer research

def calculate_gc_content(sequence):
sequence = sequence.upper()
g_count = sequence.count('G')
c_count = sequence.count('C')
gc_content = (g_count + c_count) / len(sequence) * 100
return round(gc_content, 2)

def nucleotide_frequency(sequence):
sequence = sequence.upper()
return {
'A': sequence.count('A'),
'T': sequence.count('T'),
'G': sequence.count('G'),
'C': sequence.count('C')
}

def get_complement(sequence):
complement_map = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}
sequence = sequence.upper()
return ''.join(complement_map[base] for base in sequence)

def get_reverse_complement(sequence):
return get_complement(sequence)[::-1]

def transcribe_to_rna(sequence):
sequence = sequence.upper()
return sequence.replace('T', 'U')

def translate_to_protein(rna_sequence):
codon_table = {
'AUG': 'Met', 'UUU': 'Phe', 'UUC': 'Phe',
'UUA': 'Leu', 'UUG': 'Leu', 'UCU': 'Ser',
'UCC': 'Ser', 'UCA': 'Ser', 'UCG': 'Ser',
'UAU': 'Tyr', 'UAC': 'Tyr', 'UGU': 'Cys',
'UGC': 'Cys', 'UGG': 'Trp', 'CUU': 'Leu',
'CUC': 'Leu', 'CUA': 'Leu', 'CUG': 'Leu',
'CCU': 'Pro', 'CCC': 'Pro', 'CCA': 'Pro',
'CCG': 'Pro', 'CAU': 'His', 'CAC': 'His',
'CAA': 'Gln', 'CAG': 'Gln', 'CGU': 'Arg',
'CGC': 'Arg', 'CGA': 'Arg', 'CGG': 'Arg',
'AUU': 'Ile', 'AUC': 'Ile', 'AUA': 'Ile',
'ACU': 'Thr', 'ACC': 'Thr', 'ACA': 'Thr',
'ACG': 'Thr', 'AAU': 'Asn', 'AAC': 'Asn',
'AAA': 'Lys', 'AAG': 'Lys', 'AGU': 'Ser',
'AGC': 'Ser', 'AGA': 'Arg', 'AGG': 'Arg',
'GUU': 'Val', 'GUC': 'Val', 'GUA': 'Val',
'GUG': 'Val', 'GCU': 'Ala', 'GCC': 'Ala',
'GCA': 'Ala', 'GCG': 'Ala', 'GAU': 'Asp',
'GAC': 'Asp', 'GAA': 'Glu', 'GAG': 'Glu',
'GGU': 'Gly', 'GGC': 'Gly', 'GGA': 'Gly',
'GGG': 'Gly', 'UAA': 'STOP', 'UAG': 'STOP', 'UGA': 'STOP'
}
protein = []
for i in range(0, len(rna_sequence) - 2, 3):
codon = rna_sequence[i:i+3]
amino_acid = codon_table.get(codon, '?')
if amino_acid == 'STOP':
break
protein.append(amino_acid)
return '-'.join(protein)

def analyze_sequence(sequence):
print(f"\n{'='*50}")
print(f"ANALYZING SEQUENCE: {sequence}")
print(f"{'='*50}")
print(f"Length: {len(sequence)} bases")
print(f"GC Content: {calculate_gc_content(sequence)}%")
print(f"Nucleotide Frequency: {nucleotide_frequency(sequence)}")
print(f"Complement: {get_complement(sequence)}")
print(f"Reverse Complement: {get_reverse_complement(sequence)}")
rna = transcribe_to_rna(sequence)
print(f"RNA Transcript: {rna}")
print(f"Protein Sequence: {translate_to_protein(rna)}")

# Test with TP53 - the most commonly mutated gene in human cancer
tp53_sequence = "ATGGAGGAGCCGCAGTCAGATCCTAGCGTTGAATCTGAGGAGGAGCCG"
analyze_sequence(tp53_sequence)
