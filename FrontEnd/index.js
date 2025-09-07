let div = document.getElementById("cekanjeZahteva");                                     //Preuzima HTML element koji prikazuje status čekanja.
let ostatak = document.getElementById("ostatak");                                        //Preuzima deo stranice koji se skriva tokom obrade.
let cekanjeP = document.getElementById("display");                                       //Preuzima element u koji se ispisuju poruke o toku obrade.
let pretraga = document.getElementById("pretraga");                                      //Preuzima polje u koje korisnik unosi URL proizvoda.
let csrfTag = document.getElementById("csrf");                                           //Preuzima polje za CSRF token korisnika.
let csrfkljuc = csrfTag.getAttribute("content");                                         //Preuzima sadržaj atributa "content" CSRF.

function ucitajProizvod() {
  let postoji;

  if (pretraga.value.startsWith("https://www.tehnomanija.rs/")) {                        //Proverava da li je unet link sa sajta Tehnomanije.
    div.style.display = "flex";                                                          //Prikazuje indikator da je obrada u toku.
    ostatak.style.display = "none";                                                      //Sakriva sadržaj glavne stranice dok se vrši obrada.

    fetch(`/proveraP?proizvod=${pretraga.value}`)                                        //Šalje GET zahtev serveru da proveri da li proizvod postoji u bazi.
      .then((odgovor) => {
        return odgovor.text();                                                           //Odgovor sa servera se konvertuje u običan tekst i šalje kao obećanje (promise).
      })

      .then((odgovor) => {
        if (odgovor != "ne") {                                                           //Ako server odgovori sa nečim što nije "ne", znači da proizvod postoji u bazi.
          console.log(odgovor);

          i = 1;
          interval = setInterval(() => {
            let tacke = ".".repeat(i);
            cekanjeP.innerHTML = `✅ Proizvod pronađen u bazi. Učitavamo ${tacke}`;     //Prikazuje animaciju sa tačkicama dok se proizvod učitava.
            i++;                                                                          
            // console.log(i)
            if (i == 4) {                                                               //Kada se izbroje tri tačke (tj. posle 3 sekunde), 
                                                                                        //Poziva se funkcija za preusmerenje (pronadjiUcitan) na 
                                                                                        //Stranicu sa cenama.
              pronadjiUcitan(pretraga.value);
              clearInterval(interval);
            }
          }, 1000);
        } else {
          dodajProizvod();
        }
      });
  }
}


async function dodajProizvod(LinkProizvoda) {                            //Ako proizvod ne postoji/želimo ažurirati.
  try {
    pretraga.value.includes("https://www.tehnomanija.rs/");
  } catch (nedefinisanost) {                                             //Pokušava da pristupi unetom linku putem objekta (pretraga), u slučaju 
                                                                         //Greške postavlja vrednost elementa objekta (value) na prazan string.
    console.log(nedefinisanost);
    pretraga = { value: "" };
  }

  if (LinkProizvoda && (await nedeljniNivo(LinkProizvoda)) < 7) {        //Ako je prošlo manje od 7 dana od prethodnog ažuriranja — odbija ažuriranje.
    cekanjeP.innerHTML =                                                 //Koristi se za situaciju kada proizvod postoji, a želimo prikaz cene za važeći datum.
      "❌ Moguće je vršiti ažuriranje samo na svakih 7 dana !";
    setTimeout(() => {
      cekanjeP.style.display = "none";                                   //Sakriva poruku nakon 5 sekundi i prekida funkciju.
    }, 5000);

    return;
  }

  if (pretraga.value.includes("https://www.tehnomanija.rs/") || LinkProizvoda) {      //Ako je uneti link validan izvršava se blok koda.
    cekanjeP.innerHTML =
      "Vrši se dodavanje proizvoda u bazu, molimo Vas sačekajte. <br>Ukoliko proces potraje duže od minut, molimo Vas ponovo pokušajte ⏳";
    div.style.display = "flex";                                                       //Prikazuje poruku o dodavanju proizvoda.
    fetch("/pretragaProizvoda/", {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded", "X-CSRFToken": csrfkljuc },               //Šalje POST zahtev serveru da doda novi proizvod u bazu.
      body: `pretraga=${pretraga.value ? pretraga.value : LinkProizvoda}`,
    })
      .then((odgovor) => {
        if (odgovor.status == 500) {
          greskaUZahtevu();                                                           //Ako server vrati grešku, poziva se funkcija (greskaUZahtevu)
                                                                                      //Za prikaz greške.
        }
        return odgovor.text();
      })
      .then((odgovor) => {
        window.location.href = `/ceneStrana?proizvod=1!${odgovor}`;                   //Usmerava korisnika na stranicu sa cenama za novododati proizvod.
      })
      .catch((greska) => {
        if (greska) {
          greskaUZahtevu();                                                           //Ako dođe do greške u fetch-u, poziva se greška 
                                                                                      //(Drugi tip potencijalne greške).
        }
      });
  }
}

function greskaUZahtevu() {
  i = 5;

  interval = setInterval(() => {
    cekanjeP.innerHTML = `❌ Greška je nastala, molimo Vas da pokušate ponovo. Vraćamo Vas na početnu stranicu za ${i} sekundi.`;
    i--;                                                                               //Prikazuje odbrojavanje u slučaju greške.
    
    if (i == 0) {
      window.location.href = `/`;                                                      //Kada se odbrojavanje završi, korisnik se vraća na početnu stranu.
    }
  }, 1000);
}

async function nedeljniNivo(LinkProizvoda) {
  if (LinkProizvoda.includes("https://www.tehnomanija.rs/")) {
    div.style.display = "flex";                                                       //Prikazuje poruku da li se proizvod ažurira, ili da još nije moguće.
    
    odgovorZahtev = await fetch(`/datumA?proizvod=1!${LinkProizvoda}`);               //Šalje zahtev serveru da izračuna dane od poslednjeg ažuriranja.
    obradjenOdgovor = eval(await odgovorZahtev.text());                               //Pretvara broj (odgovor od servera) koji je tipa string u tip integer.
    return obradjenOdgovor;                                                           //Vraća broj dana od poslednjeg ažuriranja.
  }
}

function pronadjiUcitan(LinkProizvoda) {
  window.location.href = `/ceneStrana?proizvod=1!${LinkProizvoda}`;                   //Preusmerava korisnika na stranicu sa cenama za već postojeći proizvod.
}
