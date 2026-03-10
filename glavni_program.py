from izdelek import Izdelek
from upravitelj_izdelkov import UpraviteljIzdelkov


upravitelj = UpraviteljIzdelkov()

izdelek1 = Izdelek("Gaming prenosnik", 1200, 2)
izdelek2 = Izdelek("Brezzicna miska", 30, 7)
izdelek3 = Izdelek("Mehanska tipkovnica", 70, 4)

upravitelj.dodaj_izdelek(izdelek1)
upravitelj.dodaj_izdelek(izdelek2)
upravitelj.dodaj_izdelek(izdelek3)