import sys
from Bio.Align import PairwiseAligner


def check(sequence):
    if not sequence or set(sequence) - set("ACDEFGHIKLMNPQRSTVWY"):
        raise ValueError("Expected standard uppercase amino acids")
    return sequence


aligner = PairwiseAligner(mode="global", match_score=0, mismatch_score=-1,
                          open_gap_score=-1, extend_gap_score=-1)
left, right = map(check, sys.argv[1:])
alignments = aligner.align(left, right)
print("Edit distance", int(-alignments.score))
print(alignments[0])
iterator = iter(alignments)
next(iterator)
print("Multiple optima", next(iterator, None) is not None)
