from izdelek import Izdelek
from upravitelj_izdelkov import UpraviteljIzdelkov
from kosarica import Kosarica


upravitelj = UpraviteljIzdelkov()

izdelek1 = Izdelek("Prenosnik", 900, 3)
izdelek2 = Izdelek("Miska", 25, 10)
izdelek3 = Izdelek("Tipkovnica", 45, 5)
izdelek4 = Izdelek("Monitor", 220, 2)

upravitelj.dodaj_izdelek(izdelek1)
upravitelj.dodaj_izdelek(izdelek2)
upravitelj.dodaj_izdelek(izdelek3)
upravitelj.dodaj_izdelek(izdelek4)

print("Seznam izdelkov:")
upravitelj.prikazi_vse_izdelke()

print(f"\nSkupna vrednost inventarja: {upravitelj.izracunaj_skupno_vrednost()} EUR")

kosarica = Kosarica()
kosarica.dodaj_v_kosarico(izdelek1)
kosarica.dodaj_v_kosarico(izdelek2)
kosarica.dodaj_v_kosarico(izdelek4)

print("\nVsebina kosarice:")
kosarica.prikazi_vsebino_kosarice()

print(f"\nSkupna vrednost za placilo: {kosarica.izracunaj_skupno_vrednost_kosarice()} EUR")