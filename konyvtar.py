class Konyv:
    def __init__(self, cim, szerzo):
        self.cim = cim
        self.szerzo = szerzo

    # Segéd metódus a könyv formázott megjelenítéséhez
    def __str__(self):
        return f"{self.cim} - {self.szerzo}"


class Konyvtar:
    def __init__(self):
        self.konyvek = []

    def hozzaad(self, cim, szerzo):
        uj_konyv = Konyv(cim, szerzo)
        self.konyvek.append(uj_konyv)

    # 2. FELADAT: __str__ metódus implementálása
    def __str__(self):
        # Végigmegyünk a könyveken, mindegyiket sztringgé alakítjuk,
        # majd összefűzzük őket sortöréssel (\n).
        return "\n".join([str(konyv) for konyv in self.konyvek])

    # 3. FELADAT: __add__ metódus implementálása (Operátor túltöltés)
    def __add__(self, masik_konyvtar):
        # Létrehozunk egy teljesen új könyvtár objektumot
        uj_gyujtemeny = Konyvtar()

        # Átmásoljuk az elemeket az első könyvtárból
        for konyv in self.konyvek:
            uj_gyujtemeny.konyvek.append(konyv)

        # Átmásoljuk az elemeket a második könyvtárból
        for konyv in masik_konyvtar.konyvek:
            uj_gyujtemeny.konyvek.append(konyv)

        return uj_gyujtemeny


# TESZTELÉS

konyvtar1 = Konyvtar()
konyvtar1.hozzaad("Egri csillagok", "Gárdonyi Géza")
konyvtar1.hozzaad("1984", "George Orwell")

konyvtar2 = Konyvtar()
konyvtar2.hozzaad("A kis herceg", "Antoine de Saint-Exupéry")
konyvtar2.hozzaad("Dűne", "Frank Herbert")

# Teszteljük az összeadást (3. feladat)
uj_konyvtar = konyvtar1 + konyvtar2

# Teszteljük a kiíratást (2. feladat)
print(uj_konyvtar)