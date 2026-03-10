from izdelek import Izdelek
from upravitelj_izdelkov import UpraviteljIzdelkov


upravitelj = UpraviteljIzdelkov()

izdelek1 = Izdelek("Prenosnik", 900, 3)
izdelek2 = Izdelek("Miska", 25, 10)
izdelek3 = Izdelek("Tipkovnica", 45, 5)

upravitelj.dodaj_izdelek(izdelek1)
upravitelj.dodaj_izdelek(izdelek2)
upravitelj.dodaj_izdelek(izdelek3)

print("Seznam izdelkov:")
upravitelj.prikazi_vse_izdelke()

print(f"\nSkupna vrednost inventarja: {upravitelj.izracunaj_skupno_vrednost()} EUR")