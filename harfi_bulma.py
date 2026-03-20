def harf_bulma(x):
    uzunluk = len(x)

    if uzunluk % 2 == 1:
        sonuc = uzunluk // 2
        return x[sonuc: sonuc + 1 ]

    else:
        son = uzunluk // 2
        return x[son -1  : son + 1]


print(harf_bulma(input("Lütfen Kelime Giriniz : ")))
