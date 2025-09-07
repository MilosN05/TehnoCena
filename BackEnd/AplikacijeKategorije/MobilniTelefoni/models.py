from django.db import models

# Create your models here.
from django.db import models
from datetime import date;

# Create your models here.
class MOB(models.Model):
    ImeProizvoda = models.CharField(max_length=9999999);
    LinkProizvoda = models.CharField(max_length=9999999);
    LinkThumbnaila = models.CharField(max_length=9999999, default="");
    Cena = models.DecimalField(decimal_places=2, max_digits=99999999);
    StCena = models.DecimalField(decimal_places=2 , max_digits=99999999);
    DatumPR = models.DateField(default=None);

    ##Imenuje svaki objekat ponaosob
    def __str__(self):
        return f"{self.ImeProizvoda} || {self.DatumPR}"