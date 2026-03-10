class Izdelek:
    def __init__(self, ime, cena, kolicina):
        self.ime = ime
        self.cena = cena
        self.kolicina = kolicina

    def prikazi_podatke(self):
        return f"Izdelek: {self.ime}, Cena: {self.cena} EUR, Kolicina: {self.kolicina}"

    def posodobi_kolicino(self, nova_kolicina):
        self.kolicina = nova_kolicina