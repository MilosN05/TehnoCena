
from selenium.webdriver import Chrome;                                  #Uvozi se klasa "Chrome" iz modula "selenium.webdriver"
from selenium.webdriver.chrome.options import Options;
from bs4 import BeautifulSoup;                                          #Uvozi se Python klasa "BeautifulSoup" iz paketa "bs4"
from datetime import date;
import time;                                                            #Uvozi se Python paket "Time"


#POKRETANJE
def pribaviProizvod(link):

    chromeOpcije = Options();                                           #Kreira se objekat klase Options (služi za dodelu opciju Chrome Drajver-u)
    driver = Chrome(options=chromeOpcije);                              #Kreira se objekat klase Chrome uz dodeljenje opcije (služi za manipulisanjem Chrome Drajver-om)
    driver.minimize_window()                                            #Metoda koja govori Drajver-u da se nakon pokrene spusti u pozadini operativnog sistema.

    driver.get(link);                                                   #Pokreće Drajver i nagoveštava mu da otpočne pregledanje strane na linku koji mu je prosleđen.

    bs4 = BeautifulSoup(driver.page_source, "html.parser");      #Dodeljuje BeautifulSoup-u u celosti učitan HTML dokument (uključujući i dinamični deo HTML-a)
                                                                        #I nagoveštava mu vršenje interpretacije #Uz upotrebu softvera (HTML parser) za analiziranje
                                                                        #HTML dokumenata.

    try:
        tProizvodIme = bs4.find("span", class_="base").text;
        linkThumbnaila = bs4.find("img", class_="gallery-placeholder__image")["src"];
        cenaProizvoda = bs4.find("span", class_="special-price").find("span", class_="price").text;                                         #U ovom odsečku se obavlja pronalazak tagova
                                                                                                                                                 #i njihovih tekstualnih vrednosti unutar unetog HTML dokumenta.
        stcenaProizvoda = bs4.find("span", class_="old-price").find("span", class_="price").text;                                           #Koristi se "Try" iskaz koji pokreće navedene funkcije
                                                                                                                                                  #Ukoliko postoji/ne postoji greška, zatvara drajver
                                                                                                                                                  #iskazom "finally".
    finally:
        driver.quit();
    return {"ImeProizvoda": tProizvodIme,
            "Cena": cenaProizvoda.replace("\xa0RSD", '').replace(".", '').replace(",", '.'),                  #Pronađena aktuelna/stara cena se preformuliše u format koji je
                                                                                                                                                    #Odgovarajući za polja baze podataka.
            "StCena": stcenaProizvoda.replace("\xa0RSD", '').replace(".", '').replace(",", '.'),
            "LinkProizvoda": link,                                                                                                                  #Ukoliko je funkcija uspešna, vraća se povratna vrednost
                                                                                                                                                    #U vidu biblioteke, sa navedenim ključevima čije su
                                                                                                                                                    #Vrednosti, tekstualne vrednosti samih tagova HTML dokumenta.
            "LinkThumbnaila": linkThumbnaila,
            "DatumPR": date.today()
            };


