import math

class SonlarYigindisi:
    def __init__(self, limit=100):
        self.limit = limit

    def hisobla(self):
        yigindi = sum(range(1, self.limit + 1))
        print(f"1 dan {self.limit} gacha bo'lgan sonlar yig'indisi: {yigindi}")
        return yigindi



class BolinuvchiSonlar:
    def __init__(self, limit=1000):
        self.limit = limit

    def hisobla_va_chiqar(self):
        sonlar = [son for son in range(1, self.limit) if son % 3 == 0 and son % 5 == 0]
        print(f"1000 gacha bo'lgan 3 ga va 5 ga bo'linadigan sonlar ({len(sonlar)} ta):")
        print(sonlar)
        return sonlar


class Uchburchak:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def tekshirish(self):
        if (self.a + self.b > self.c) and (self.a + self.c > self.b) and (self.b + self.c > self.a):
            return True
        return False

    def chizish(self):
        if not self.tekshirish():
            print("Xato: Bunday tomonlar bilan uchburchak yasab bo'lmaydi!")
            return

        print("\nKonsolda ramziy uchburchak ko'rinishi:")
        balandlik = 6
        for i in range(1, balandlik + 1):
            print(" " * (balandlik - i) + "*" * (2 * i - 1))

    def info(self):
        if self.tekshirish():
            perimetr = self.a + self.b + self.c
            p = perimetr / 2
            yuza = math.sqrt(p * (p - self.a) * (p - self.b) * (p - self.c))
            print(f"\nUchburchak tomonlari: a={self.a}, b={self.b}, c={self.c}")
            print(f"Perometri: {perimetr}")
            print(f"Yuzasi: {yuza:.2f}")
        else:
            print("Xato: Kiritilgan tomonlardan uchburchak hosil qilib bo'lmaydi.")