def harf_bulma(x):
    uzunluk = len(x)

    if uzunluk % 2 == 1:
        sonuc = uzunluk // 2
        return x[sonuc: sonuc + 1 ]

    else:
        son = uzunluk // 2
        return x[son -1  : son + 1]


print(harf_bulma(input("Lütfen Kelime Giriniz : ")))

# return kullanımı : return ekrana yazı yazmaz. fonksiyonda bulunan sonucu dışarı aktarır. print ile ekrana yazdırır.

'''
return olmadan nasıl yapılır? 

def harf_bulma(x):
    uzunluk = len(x)

    if uzunluk % 2 == 1:
        sonuc = uzunluk // 2
        print (x[sonuc: sonuc + 1 ])

    else:
        son = uzunluk // 2
        print( x[son -1  : son + 1])

harf_bulma(input("lütfen kelime giriniz : "))

şeklinde yazılır.

'''