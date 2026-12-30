def to_rna(dna_strand):
    dict = {'G':'C', 'C':'G', 'T':'A', 'A':'U'}
    rna = []

    for char in dna_strand:
        if char in dict:
            rna.append(dict[char])

    return ''.join(rna)