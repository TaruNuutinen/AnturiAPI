# AnturiAPI spec

Tehtäväsi on suunnitella ja toteuttaa REST API kuvitteellisen tehdashallin
lämpötila-anturidatan keräämiseen. Anturit lähettävät tietyin väliajoin
datapaketin palvelimelle. Tällä hetkellä mittaavat vain lämpötilaa. Jokainen
anturi tietää oman id:n, muttei mihin lohkoon se kuuluu. Lohkot ovat fyysisiä
alueita, joihin jokainen anturi kuuluu. Lämpötilat Celsius asteina yhden
desimaalin tarkkuudella. Anturiin virhetilan tunnistus. Virhetilassa ei lähetä
lämpötilatietoja. Ilmoittaa virhetilasta palvelimelle. Voidaan muuttaa
ohjelmallisesti normaali- tai virhetilaan.

Sovelluksella voi:

- Lisätä antureita järjestelmään
- Muuttaa anturin tilaa
- Muuttaa lohkoa, johon anturi kuuluu
- Poistaa yksittäinen mittatulos
- Listata kaikki anturit (Näytetään tunniste, lohko ja tila)
- Listata tietyn lohkon anturit (Näytetään tunniste, tila sekä viimeisin
  mitta-arvo ja sen aikaleima)
- Näyttää yksittäisen anturin kaikki tiedot (Näytetään tunniste, lohko, tila ja
  mitta-arvot ajanhetkille)
  - oletuksena 10 mittatulosta
  - näkymässä voidaan valita myös näyttämään mitta-arvo tiettyjen ajankohtien
    välille
- Näyttää yksittäisen anturin kaikki tilamuutokset ajankohtineen
- Hakea anturit niiden nykyisen tilan mukaan (näytetään tunniste, lohko ja tila)
- Näyttää listan tilamuutoksista, jotka esiintyvät annettujen syötteiden
  (end_time&start_time) mukaan rajatulla alueella.
  - Näistä on mahdollista frontissa tehdä haluttu graafi
  - Palauttaa: tilamuutoksen_id, anturi_id, aikaleima, tila

## Resurssit

Näiden pohjalta rakennetaan tietokantataulut sopivilla suhteilla, Jokaisella
resurssilla on oma tietokantataulunsa.

### Anturi

- ID int (unique) ei voi muuttaa
- Lohko, muutettavissa
- Tila normaali/virhe (boolean)
- Mittatulokset (lista)

### Measurement (anturista)

- id int (unique)
- lämpötila float (Celsius yhden desimaalin tarkkuudella)
- aikaleima
- anturi (viittauksena anturi.id) int

### Tila

- Tila: Boolean(True/False)
- aikaleima
- anturi (viittauksena antrui.id) int

## Endpointit

### Anturit

#### Kaikki anturit

- GET `/anturit`
- Palauttaa listan antureita (Tunniste, lohko ja tila)
- `{"id": 1, "lohko": "A13_13", "Tila": True}`

#### Tietyn lohkon anturit

- GET `/anturit/{lohko}`
- Palauttaa listan tietyn lohkon antureista (Tunniste, tila ja viimeisin
  mitta-arvo ja sen aikaleima)
- `{"anturin_id": 1, "Tila": True, "lämpötila": 18,1, "aikaleima": vvvv-kk-ppT00:00:00}`
- jos lohkoa ei löydy palauttaa 404 ("lohkoa {lohko} ei löydy")

#### Yksittäinen anturi

- GET `/anturit/{id}`
- Palauttaa (Tunniste(jättäisin tämän pois, koska haetaan jo tunnisteen avulla),
  lohko, tila ja mitta-arvot ajanhetkille(oletuksena 10 uusinta))
- `{"id": 1, "lohko": "A13_13", "Tila": True, [10 kpl lista/dict mitta-arvoista ja aikaleimoista]`
- jos id:tä ei löydy palauttaa 404 ("id:tä ei löydy")
- suodatus mitta-arvot tiettyjen ajankohtien välille
- `?start=206-11-01T00:00:00&end=206-11-05T23:59:59`

#### Lisätä antureita järjestelmään

- POST `/anturit`
- Sisään tulee `{"lohko": "A13_13"}`
- Anturille tulee myös uniikki id.
- Anturin tila oletuksena: true
- palauttaa luodun tietokanta-objektin, 201 Created

#### Muuttaa anturin tilaa

- PUT `/anturit/{id}/tila`
- Sisään tulee `{"tila": true}`
- jos id:tä ei löydy palauttaa 404 ("id:tä ei löydy")

#### Muuttaa anturin lohkoa

- PUT `/anturit/{id}/lohko`
- Sisään tulee `{"lohko": "B1_2"}`
- jos id:tä ei löydy palauttaa 404 ("id:tä ei löydy")

### Tilat

#### Yksittäisen anturin tilamuutokset

- GET `/tila/{id}`
- Palauttaa listan kaikista anturin tilamuutoksista ajankohtineen
- jos id:tä ei löydy palauttaa 404 ("id:tä ei löydy")

#### Hakee anturit tilan mukaan

- GET `/tila?Tila=True`
- Palauttaa kaikki anturit pyydetyn tilan mukaan
- `{"id": 1, "lohko": "A13_13", "Tila": True}`

#### Graafi

- GET `/tila/graafi?start=2026-11-01&end=2026-11-30`
- Palauttaa kaikki tilamuutokset, jotka sattuvat valitulle ajankohdalle.
- FrontEnd voi päättää mistä asioista haluaa graafin piirtää
- `{"anturi_id": 1, "Tila": False, "aikaleima": "2026-11-01T09:45:00"}`

### Mittatulokset

#### Tallentaa mittatuloksen tietokantaan

- POST `/measurement`
- Sisään tulee `{"anturi_id": 1, "lämpötila": 21.1}`
- Mittatulokselle tulee myös uniikki id sekä aikaleima.
- Palauttaa luodun tietokanta-objektin, 201 Created

#### Poistaa yksittäisen mittatuloksen

- DELETE `/measurement/{id}`
- Id on mittaustuloksen tunniste, jos ei löydy palauttaa 404 ("id:tä ei löydy")
- onnistuessa palautuu: No Contet, 204

## Projektipuu

Luodaan sovellus app-kansioon, jonka alla on oma routers-hakemisto. Sieltä
löytyy jokaiselle resurssille omat endpointit omissa router-tiedodstoissaan.
Näissä ei tehdä mitään muuta kuin kutsutaan database-paketin moduuleja ja niissä
olevia funktioita

App-hakemiston alta löytyy myös database-hakemisto, jossa on kaikki
CRUD-toiminnallisuuksiin liittyvät asiat, jokainene resurssi omissa
tiedostoissaan sekä SQL-mallien mallit omassa models.py tiedostossaan.

- /app
  - /routers
    - measurement.py
    - anturit.py
    - tila.py
  - /database
    - database.py
    - models.py
    - tila_crud.py
    - anturit_crud.py
    - measurement_crud.py
  - main.py
  - anturi.db
