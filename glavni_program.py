from izdelek import Izdelek
from upravitelj_izdelkov import UpraviteljIzdelkov
from kosarica import Kosarica


upravitelj = UpraviteljIzdelkov()

izdelek1 = Izdelek("Gaming prenosnik", 1200, 2)
izdelek2 = Izdelek("Brezzicna miska", 30, 7)
izdelek3 = Izdelek("Mehanska tipkovnica", 70, 4)
izdelek4 = Izdelek("Monitor", 220, 2)

upravitelj.dodaj_izdelek(izdelek1)
upravitelj.dodaj_izdelek(izdelek2)
upravitelj.dodaj_izdelek(izdelek3)
upravitelj.dodaj_izdelek(izdelek4)

kosarica = Kosarica()
kosarica.dodaj_v_kosarico(izdelek1)
kosarica.dodaj_v_kosarico(izdelek2)
kosarica.dodaj_v_kosarico(izdelek4)

print("Vsebina kosarice:")
kosarica.prikazi_vsebino_kosarice()

print(f"\nSkupna vrednost za placilo: {kosarica.izracunaj_skupno_vrednost_kosarice()} EUR")