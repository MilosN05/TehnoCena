from django.contrib import admin            #Uvozi admin funkciju iz modula "django.contrib"
from .models import ATD                     #Uvozi kreiran model "ATD"
# Register your models here.
admin.site.register(ATD)                    #Registruje kreiran model/aplikaciju u admin panel sajta.