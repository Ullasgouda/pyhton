def cigar(cig, wekend):
    if wekend:
        if cig >= 40:
            return 1
        else:
            return 0
    elif cig >= 40 and cig <= 60:
        return 1
    else:
        return 0


print(cigar(30, 0))
print(cigar(50, 0))
print(cigar(70, 1))
