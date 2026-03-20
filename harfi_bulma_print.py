def harf_bulma(x):
    uzunluk = len(x)

    if uzunluk % 2 == 1:
        sonuc = uzunluk // 2
        print (x[sonuc: sonuc + 1 ])

    else:
        son = uzunluk // 2
        print( x[son -1  : son + 1])

harf_bulma(input("lütfen kelime giriniz : "))