#1-misol
soat = int(input("soatni kiriting: "))

if soat >= 6 and soat <= 12:
    print("Ertalab coffe iching!")
elif soat >= 12 and soat <= 18:
    print("Tushlik vaqti!")
elif soat >= 18 and soat <= 23:
    print("Kechki ovqat va dam olish vaqti!")
elif soat <= 23 and soat >= 6:
    print("Uxlash vaqti! ")

#2-misol
foiz = int(input("Batareya foizini kiriting (0-100): "))

if foiz > 80:
    print("Batareya yaxshi holatda!")
elif foiz >= 50:
    print("Batareya o‘rtacha, ehtiyot bo‘ling")
elif foiz >= 20:
    print("Batareya kam, zaryad qiling!")
else:
    print("Batareya juda kam, darhol zaryad qiling!")

#3-misol
km = int(input("Masofani kilometrda kirit: "))

if km < 2:
    print("Piyoda yuring!")
elif km >= 2 and km <= 10:
    print("Velosipedda boring! ")
elif km >= 10 and km <= 50:
    print('Avtobusda boring! ')
elif km >= 50:
    print("Poyezd yoki moshina tanlanlang! ")
