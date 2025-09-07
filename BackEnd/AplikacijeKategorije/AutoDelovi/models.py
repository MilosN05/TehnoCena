from django.db import models
from datetime import date;

# Create your models here.
class ATD(models.Model):                                                             #Kreira se klasa ATD putem nadklase (klase roditelj) models.Model, od strane Djanga
                                                                                     #Prepoznat kao model/aplikacija.

    ImeProizvoda = models.CharField(max_length=9999999);                             #Kreira se atribut klase i preuzima ulogu string polja (polja za unos karaktera) u bazi podataka.
    LinkProizvoda = models.CharField(max_length=9999999);                            #Kreira se atribut klase i preuzima ulogu string polja (polja za unos karaktera) u bazi podataka.
    LinkThumbnaila = models.CharField(max_length=9999999, default="");               #Kreira se atribut klase i preuzima ulogu string polja (polja za unos karaktera) u bazi podataka.
    Cena = models.DecimalField(decimal_places=2, max_digits=99999999);               #Kreira se atribut klase i preuzima ulogu decimalnog, numeričkog polja (polja za unos brojeva)
                                                                                     #U bazi podataka.

    StCena = models.DecimalField(decimal_places=2, max_digits=99999999);             #Kreira se atribut klase i preuzima ulogu decimalnog, numeričkog polja (polja za unos brojeva)
                                                                                     #U bazi podataka.

    DatumPR = models.DateField(default=None);                                        #Kreira se atribut klase i preuzima ulogu datum polja (polja za unos datuma) U bazi podataka.

    ##Imenuje svaki objekat ponaosob
    def __str__(self):                                                               #Definiše magičnu metodu __str__ koja se saziva za svaki objekat individualno.
        return f"{self.ImeProizvoda} || {self.DatumPR}"                              #Povratna vrednost funkcije kada se tada magična metoda sazove.