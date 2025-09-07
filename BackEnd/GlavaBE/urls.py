"""BackEnd URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/2.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path                                                #Uvozi funkciju "path" koja će omogućiti korisnicima da šalju zahteve serveru (ujedno i serveru da šalje
                                                                            #Odgovore) i pristupe određenom sadržaju.
from django.conf import settings                                            #Uvozi objekat "settings" za dodatne izmene ruta kojima se šalju zahtevi i odgovori.
from django.conf.urls.static import static
from AplikacijeKategorije.upravljanjeZahtevima.views import (PronadjiProizvod,
                                                             homeStrana, ponudaStrana,  #Uvozi sve kreirane funkcije kojima će upravljati zahtevima koji stižu od klijenata.
                                                             ceneStrana,proveraPostojanostiStrana, datumAzuriranja);

urlpatterns = [
    path('admin/', admin.site.urls),                                        #Kreira rutu "admin/" i povezuje ga sa funkcijom za zahtev "admin.site.urls"
    path("pretragaProizvoda/", PronadjiProizvod),                           #Kreira rutu "pretragaProizvoda/" i povezuje ga sa funkcijom za zahtev "PronadjiProizvod"
    path("", homeStrana ),                                                  #Kreira rutu "/" i povezuje ga sa funkcijom za zahtev "homeStrana"
    path("ponuda/", ponudaStrana ),                                         #Kreira rutu "ponuda/" i povezuje ga sa funkcijom za zahtev "ponudaStrana"
    path("ceneStrana/", ceneStrana),                                        #Kreira rutu "ceneStrana/" i povezuje ga sa funkcijom za zahtev "ceneStrana"
    path("proveraP/", proveraPostojanostiStrana),                           #Kreira rutu "proveraP/" i povezuje ga sa funkcijom za zahtev "proveraPostojanostiStrana"
    path("datumA/", datumAzuriranja)                                        #Kreira rutu "datumA/" i povezuje ga sa funkcijom za zahtev "datumAzuriranja"

] + static(settings.STATIC_URL, document_root = settings.STATICFILES_DIRS[0]);          #Kreira rutu "static/" i povezuje ga sa lokacijom static fajlova (dodeljen u settings.py)
