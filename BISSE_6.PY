def DigitCountSum(n):
    s = str(abs(n))
    soni = len(s)
    yigindisi = sum(int(raqam) for raqam in s)
    return soni, yigindisi

# Sinov
for n in [123, 4567, 89]:
    cnt, sm = DigitCountSum(n)
    print(f"{n} sonida {cnt} ta raqam bor, yig'indisi: {sm}")