def InvertDigit(n):
    # Sonni matnga o'girib, teskarilab, yana songa aylantiramiz
    return int(str(n)[::-1])

# Sinov
for n in [123, 456, 789]:
    print(f"{n} teskarisi: {InvertDigit(n)}")