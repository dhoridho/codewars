def DNA_strand(dna):
    # code here
    comp_dna = ""
    for char in dna:
        if char == "A":
            comp_dna += "T"
        if char == "T":
            comp_dna += "A"
        if char == "G":
            comp_dna += "C"
        if char == "C":
            comp_dna += "G"
        else:
            comp_dna += ""
    
    return comp_dna
    
    
# =============================================================================

# Global karena nilainya ga berubah
reference = { "A":"T",
                "T":"A",
                "C":"G",
                "G":"C"
                }
def DNA_strand(dna):
    return "".join([reference[x] for x in dna])