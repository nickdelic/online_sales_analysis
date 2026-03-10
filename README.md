# online_sales_analysis
Projekt za analizo spletne prodaje z uporabo OOP konceptov v Pythonu in Git verzioniranja
## Opis projekta
Projekt omogoca:
- dodajanje izdelkov
- prikaz izdelkov
- posodabljanje kolicine izdelkov
- odstranjevanje izdelkov po imenu
- upravljanje kosarice kupca
- izracun skupne vrednosti inventarja
- izracun skupne vrednosti kosarice
### izdelek.py
Vsebuje razred `Izdelek`
Atributi:
- ime
- cena
- kolicina

Metode:
- `prikazi_podatke()`
- `posodobi_kolicino(nova_kolicina)`
### upravitelj_izdelkov.py
Vsebuje razred `UpraviteljIzdelkov`
Metode:
- `dodaj_izdelek(izdelek)`
- `odstrani_izdelek_po_imenu(ime_izdelka)`
- `prikazi_vse_izdelke()`
- `izracunaj_skupno_vrednost()`
### kosarica.py
Vsebuje razred `Kosarica`
Metode:
- `dodaj_v_kosarico(izdelek)`
- `prikazi_vsebino_kosarice()`
- `izracunaj_skupno_vrednost_kosarice()`
### glavni_program.py
Glavna datoteka za zagon in testiranje sistema
## Namen projekta
Namen projekta je prikazati:
- uporabo objektno usmerjenega programiranja v Pythonu
- delo z Git vejami
- spajanje vej in resevanje konfliktov
- uporabo `.gitignore`
- dokumentiranje projekta z `README.md`