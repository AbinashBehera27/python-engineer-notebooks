def to_rna(dna_strand):
    dna_rna_map = {'G':'C', 'C':'G', 'T':'A', 'A':'U'}
    rna = []

    for char in dna_strand:
        if char in dna_rna_map:
            rna.append(dna_rna_map[char])

    return ''.join(rna)