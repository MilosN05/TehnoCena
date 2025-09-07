import datetime                                                             #Uvoz modula "datetime" za rad sa datumima, satima ...
import random                                                               #Uvoz modula "random za rad sa nasumičnim vrednostima

from django.http import HttpResponse;
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render;                                        #Uvoz Django klasa, funkcija neophodnih za upravljanje zahtevima
from django.core.paginator import Paginator
from glavniDeo.main import pribaviProizvod;                                 #Uvoz kreirane aplikacije za rad sa Selenium-om i Google Drajver-om



##Kategorije
from ..TVFOTO.models import RLT;                                            #Uvoz klase RLT Python fajla models.py
from ..MaliKAparati.models import MKA;                                      #Uvoz klase MKA Python fajla models.py
from ..LepotaZdravlje.models import LIZ;                                    #Uvoz klase LIZ Python fajla models.py
from ..KlimeIGRejanje.models import KIG;                                    #Uvoz klase LIZ Python fajla models.py
from ..ITGaming.models import ITG;                                          #...
from ..BelaTehnika.models import BET;
from ..MobilniTelefoni.models import MOB;
from ..AutoDelovi.models import ATD;


##POMOĆNE FUNKCIJE
def PFunkcijeKategorije(id):
    funkcije = [RLT, MKA, LIZ, KIG, ITG, BET, MOB, ATD];                    #Unos svih modela u jedan niz
    return funkcije[id];                                                    #Na osnovu upisanog argumenta za id, prosleđuje se povratna vrednost u vidu odgovarajućog modela.



def obrisiVisak(biblioteka):
    biblioteka.reverse();                                                   #Menja se redosled elemenata u bazi.
    iskorisceniElementi = [];
    unikatnaLista = [];
    for element in biblioteka:                                              #Poziva se for petlja kojim se proverava da li se pojedin proizvod već pojavio u dostupnim objektima
                                                                            #Niza "iskorisceniElementi"  date kategorije, ukoliko jeste, sve ostale iste objekte,
                                                                            # odnosno sa istim nazivom zanemari, ukoliko nije dodeli ga nizu "unikatnaLista"
        if (element.ImeProizvoda not in iskorisceniElementi):
            unikatnaLista.append(element)
            iskorisceniElementi.append(element.ImeProizvoda)

    return unikatnaLista                                                    #Neka je povratna vrednost niz "unikatnaLista"


def izaberiNasumicno(broj):


    RLTproizvodi = obrisiVisak([*RLT.objects.all()]);                       #Briše se višak modela RLTproizvodi
    ITGaming = obrisiVisak([*ITG.objects.all()]);                           #Briše se višak modela ITGaming
    KlimeGrejanje = obrisiVisak([*KIG.objects.all()]);                      #Briše se višak modela KlimeGrejanje
    LepotaZdravlje = obrisiVisak([*LIZ.objects.all()]);                     #...
    MaliKAparati = obrisiVisak([*MKA.objects.all()]);
    BelaTehnika = obrisiVisak([*BET.objects.all()]);
    MobilniTelefoni = obrisiVisak([*MOB.objects.all()]);
    AutoDelovi = obrisiVisak([*ATD.objects.all()]);
    print(MobilniTelefoni)
    SkupSvihKategorija = [RLTproizvodi, ITGaming, KlimeGrejanje, LepotaZdravlje,  MobilniTelefoni, BelaTehnika,MaliKAparati , AutoDelovi];

   
    proizvodi=[];

    while (len(proizvodi) < broj ):                                          #Funkcija se obavlja sve dok je broj elemenata niza "proizvodi" manji od prosledjenog argumenta "broj".

        random.shuffle(SkupSvihKategorija)                                   #Mešanje pozicija elemenata u nizu "SkupSvihKategorija".
        if (len(SkupSvihKategorija) == 0):
            break;                                                           #Čitava while petlja se obustavlja ako niz "SkupSvihKategorija ostane prazan.

        for i in SkupSvihKategorija:                                         #Ulazi se u novu for petlju, pristupa se svakom elementu (proizvodu) nasumično izabrane kategorije.

            if (len(i) != 0):
                indexElementa = random.randint(0, len(i )- 1);            #Bira se broj od 0 do broja (broj proizvoda kategorije - 1).
                proizvod = i[indexElementa];
                proizvodi.append(proizvod);                                  #Dodeljuje se izabran proizvod u listu "proizvodi".
                i.pop(indexElementa);                                        #Izabran proizvod se briše iz kategorije (kao element niza, ne briše se iz baze podataka).
                break;                                                       #Prekid petlje.

            else:
                SkupSvihKategorija.remove(i);                                #Ukoliko je kategorija prazna, izbaci je iz niza "SkupSvihKategorija".

                break;


    return proizvodi;


def postoji(zahtev):
    strana =1;
    link = zahtev.GET["proizvod"];                                           #Pristupa se ključu vrednosti ključa "proizvod".
    if (zahtev.GET is not None):
        if ('!' in link):                                                    #Ukoliko postoji karakter "!" pokreni dati blok koda.
            strana = int(zahtev.GET["proizvod"].split("!")[0])               #Razvoji string na dva dela, pretvori prvi deo u broj (iza karaktera "!") i dodeli ga promenljivoj.
            
            link = zahtev.GET["proizvod"].split("!")[1]                      #Razvoji string na dva dela, pristupi drugom delu i dodeli ga promenljivoj.
            
          
        for i in range(0, 8):                                                #Neka for petlja obnavlja date operacije 8 puta (i neka "i" preuzme prvo vrednost od 0).

            trazeniProizvod = PFunkcijeKategorije(i).objects.filter(LinkProizvoda=link);       #Vrši pronalazak objekta (proizvoda) iz date kategorije, koji odgovara navedenom linku.

            if (trazeniProizvod):
                return {"proizvod": trazeniProizvod, "strana": strana};                        #Ako proizvod postoji, kreiraj biblioteku sa njegovim podacima i neka se on prenese
                                                                                               #Zajedno sa njima.

    return [];



##ODSEČAK ZA UPRAVLJANJE ZAHTEVA
def PronadjiProizvod(zahtev):

    idKategorije = None;                                                                      #Inicijalizuje promenljivu koja će čuvati ID kategorije proizvoda.
    moguceKategorije= ["tv-foto", "mali-kucni-aparati","lepota-i-zdravlje","klime-grejanje","it-gaming", "bela-tehnika", "telefoni", "auto-oprema"];
    dekodiranZahtev = zahtev.POST["pretraga"];                                                #Dobija vrednost iz POST zahteva za ključ "pretraga".

    for i, y in zip(moguceKategorije, range(0,8)):                                            #Prolazi kroz sve kategorije zajedno sa njihovim indeksom (y preuzima broj indeksa).

        if (i in dekodiranZahtev):                                                            #Ako se ime kategorije nalazi u korisničkom zahtevu (preciznije, korisnički zahtev je
                                                                                              # link).

            idKategorije = y;                                                                 #Postavlja ID kategorije na odgovarajući indeks.

            break;                                                                            # Prekida petlju kada nađe prvu odgovarajuću kategoriju.


    FunkcijaKategorije = PFunkcijeKategorije(idKategorije);                                   #Poziva funkciju koja vraća model za datu kategoriju.

    proizvod = pribaviProizvod(dekodiranZahtev);                                              #Dobija podatke o proizvodu na osnovu Selenium Drajver-a

    FunkcijaKategorije.objects.create(**proizvod);                                            # Kreira novi zapis u bazi podataka sa podacima proizvoda
    brojProizvoda = FunkcijaKategorije.objects.count();                                       # Broji koliko ukupno proizvoda postoji u toj kategoriji
    dodatProizvod = FunkcijaKategorije.objects.all()[brojProizvoda - 1].LinkProizvoda;        # Preuzimanje linka zadnjeg dodatog proizvoda.
    
    return HttpResponse(dodatProizvod)                                                        # Vraća HTTP odgovor sa linkom dodatog proizvoda


def homeStrana(zahtev):
    print(zahtev)                                                                             # Štampa ceo HTTP zahtev u konzolu, korisno za debug (pronalazak i otklanjanje grešaka).
    nasumicniProizvodi = izaberiNasumicno(8);                                                 # Poziva funkciju koja nasumično bira 8 proizvoda.
   

    return render(zahtev, "index.html", {"proizvodi": nasumicniProizvodi});     # Renderuje HTML stranicu "index.html" i prosleđuje izabrane proizvode.

def ponudaStrana(zahtev):
    nasumicniProizvodi = izaberiNasumicno(100);
    return render(zahtev, "htmlF/prikazProizvoda.html", {"proizvodi": nasumicniProizvodi});


def datumAzuriranja(zahtev):

    trazeniProizvod = postoji(zahtev);                                                      # Poziva funkciju koja proverava da li proizvod postoji i vraća njegov zapis.

    if (len(trazeniProizvod["proizvod"])):                                                  #Ako postoji bar jedan proizvod.
        razlikaUDanima = ((trazeniProizvod["proizvod"])[len(trazeniProizvod["proizvod"]) - 1].DatumPR) - datetime.date.today();
        #Računa razliku u danima između datuma poslednjeg ažuriranja i današnjeg datuma

        return HttpResponse(abs(razlikaUDanima.days));                                      #Vraća apsolutnu vrednost razlike u danima kao HTTP odgovor.
    return HttpResponse(7)                                                                  # Ako proizvod ne postoji, vraća 7 dana kao podrazumevanu vrednost.

def proveraPostojanostiStrana(zahtev):
    
    trazeniProizvod = postoji(zahtev);
    
    if (len(trazeniProizvod)):
        return HttpResponse(trazeniProizvod["proizvod"][0].LinkProizvoda)                   #Vraća link prvog pronađenog proizvoda.

    else:
        return HttpResponse("ne");                                                          #Ako proizvod ne postoji, vraća string "ne".
    

def ceneStrana(zahtev):

    objekat = [*(postoji(zahtev)["proizvod"])];                                             #Dobija niz ("Query set", niz kojim Django radi sa objektima)proizvoda iz
                                                                                            #Funkcije "postoji" i pravi običan niz od njega.
    objekat.reverse();                                                                      #Obrće redosled elemenata niza kako bi najnoviji proizvodi bili prvi.

    trazeniProizvod = Paginator(objekat, 10)                                       #Kreira se raspodela koliko će biti potrebno strana za 10 proizvoda po strani.
 
    try:
        return render(zahtev, "htmlF/prikazCena.html", {"proizvodi":trazeniProizvod.page(postoji(zahtev)["strana"]).object_list});
    except:
        print("NEMA")                                                                       #Ako nema više strana za listanje baze na datoj stranici, ispisuje "NEMA" u konzolu.
        return HttpResponse("nema");                                                        #Vraća HTTP odgovor "nema" kao poruku korisniku.