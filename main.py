
print("Günlük Harcama Hesaplayıcı")

toplam = 0

for i in range(1, 4):
    harcama = float(input(f"{i}. harcamanızı giriniz: "))
    toplam += harcama

print(f"Toplam harcamanız: {toplam} TL")

if toplam > 500:
    print("Bugün fazla harcama yaptınız.")
else:
    print("Harcamanız normal seviyede.")
