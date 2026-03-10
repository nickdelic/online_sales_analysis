class Kosarica:
    def __init__(self):
        self.izdelki_v_kosarici = []

    def dodaj_v_kosarico(self, izdelek):
        self.izdelki_v_kosarici.append(izdelek)

    def izracunaj_skupno_vrednost_kosarice(self):
        return sum(izdelek.cena for izdelek in self.izdelki_v_kosarici)

    def prikazi_vsebino_kosarice(self):
        if not self.izdelki_v_kosarici:
            print("Kosarica je prazna.")
            return

        for izdelek in self.izdelki_v_kosarici:
            print(f"{izdelek.ime} - {izdelek.cena} EUR")