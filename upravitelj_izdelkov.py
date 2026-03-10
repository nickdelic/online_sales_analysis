from izdelek import Izdelek


class UpraviteljIzdelkov:
    def __init__(self):
        self.seznam_izdelkov = []

    def dodaj_izdelek(self, izdelek):
        self.seznam_izdelkov.append(izdelek)

    def prikazi_vse_izdelke(self):
        if not self.seznam_izdelkov:
            print("Ni izdelkov na voljo.")
            return

        for izdelek in self.seznam_izdelkov:
            print(izdelek.prikazi_podatke())

    def izracunaj_skupno_vrednost(self):
        return sum(izdelek.cena * izdelek.kolicina for izdelek in self.seznam_izdelkov)