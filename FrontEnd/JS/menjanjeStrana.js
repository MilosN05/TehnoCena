let URLQ = window.location.search;                                                    //Uzima deo URL-a koji sadrži upitne (?) parametre.
let parametriURLa = new URLSearchParams(URLQ.split("!")[0]);                          //Izvlači samo prvi deo pre "!" iz URL-a (npr. ?proizvod=1)
                                                                                      //I pretvara ga u objekat za lakše čitanje parametara.

let trenutnaStrana = parametriURLa.get("proizvod");                                   //Dobija vrednost parametra proizvod, tj. broj trenutno   
                                                                                      //Prikazane stranice.
let prethodni = document.getElementById("prT");                                       //Preuzima taster za prelazak na prethodnu stranicu.
let naredna = document.getElementById("slT");                                         //Preuzima taster za prelazak na narednu stranicu.

if (trenutnaStrana == 1) {
  prethodni.style.visibility = "hidden";                                           //Ako je korisnik na prvoj stranici, dugme "prethodna" sakriva.
  prethodni.style.pointerEvents = "none";                                          //Taster se deaktivira, da nije moguće kliknuti na njega.
}


fetch(`/ceneStrana/?proizvod=${eval(trenutnaStrana) + 1}!${URLQ.split("!")[1]}`)      //Šalje zahtev kojim se proverava da li postoji naredna
                                                                                      //Stranica.
  .then((odgovor) => odgovor.text())
  .then((odgovor) => {
    if (odgovor == "nema") {
      naredna.style.visibility = "hidden";                                            
                                                                                      //Ako server vrati "nema" (nema više stranica), taster
                                                                                      //"naredna" se sakriva i deaktivira.
      naredna.style.pointerEvents = "none";
      
    }
    console.log(odgovor);
  });

prethodni.addEventListener("click", () => {                                           //Dodaje se tasteru "prethodni", da reaguje na dodir. 
                                                                                      
                                                                                      
  window.location.href = window.location.href.replace(                                //Kada se klikne na taster "prethodna", stranica 
    `proizvod=${trenutnaStrana}!`,                                                    //Se osvežava sa upitom "trenutnaStrana - 1".
    `proizvod=${eval(trenutnaStrana) - 1}!`                                           //Drugčije rečeno, šalje se zahtev za pristup prethodnoj
                                                                                      //Stranici datog artikla.
  );
});

naredna.addEventListener("click", () => {                                             //Dodaje se tasteru "naredna", da reaguje na dodir.
  window.location.href = window.location.href.replace(                                //Kada se klikne na taster "naredna", stranica
    `proizvod=${trenutnaStrana}!`,                                                    //Se osvežava sa upitom "trenutnaStrana - 1".
    `proizvod=${eval(trenutnaStrana) + 1}!`                                           //Drugčije rečeno, šalje se zahtev za pristup narednoj
                                                                                      //Stranici datog artikla (ako postoji).
  );
});
