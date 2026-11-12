# AnturiAPI spec

Tehtäväsi on suunnitella ja toteuttaa REST API kuvitteellisen tehdashallin
lämpötila-anturidatan keräämiseen. Anturit lähettävät tietyin väliajoin
datapaketin palvelimelle. Tällä hetkellä mittaavat vain lämpötilaa. Jokainen
anturi tietää oman id:n, muttei mihin lohkoon se kuuluu. Lohkot ovat fyysisiä
alueita, joihin jokainen anturi kuuluu. Lämpötilat Celsius asteina yhden
desimaalin tarkkuudella. Anturiin virhetilan tunnistus. Virhetilassa ei lähetä
lämpötilatietoja. Ilmoittaa virhetilasta palvelimelle. Voidaan muuttaa
ohjelmallisesti normaalitilaan.

- Lisätä antureita järjestelmään
- Muuttaa anturin tilaa
- Muuttaa lohkoa johon anturi kuuluu
- Poistaa yksittäinen mittatulos

- Listaamaan kaikki anturit (Näytetään tunniste, lohko ja tila)
- Listaamaan tietyn lohkon anturit (Näytetään tunniste, tila sekä viimeisin
  mitta-arvo ja sen aikaleima)
- Näyttämään yksittäisen anturin kaikki tiedot (Näytetään tunniste, lohko, tila
  ja mitta-arvot ajanhetkille)
  - oletuksena 10 mittatulosta
  - näkymässä voidaan valita myös näyttämään mitta-arvo tiettyjen ajankohtien
    välille
- näyttämään yksittäisen anturin kaikki tilamuutokset ajankohtineen
- Hakea anturit niiden nykyisen tilan mukaan (näytetään tunniste, lohko ja tila)
- Näyttää graafin virhetilanteiden esiintymisajankohdista

## Resurssit

Näiden pohjalta rakennetaan tietokantataulut sopivilla suhteilla, Jokaisella
resurssilla on oma tietokantataulunsa.

### Data (anturista)

- id int (unique)
- lämpötila float (Celsius yhden desimaalin tarkkuudella)
- aikaleima
- anturi (viittauksena anturi.id) int

### Anturi

- ID int (unique) ei voi muuttaa
- Tila normaali/virhe (boolean)
- Data (lista)
- Lohko, muutettavissa

### Tila

- Tila: false (boolean)
- aikaleima
- anturi (viittauksena antrui.id) int

## Endpointit

### Kaikki anturit

- GET `/anturit`
- Palauttaa listan antureita (Tunniste, lohko ja tila)
- `{"id": 1, "lohko": "A13_13", "Tila": True}`

### Tietyn lohkon anturit

- GET `/anturit/{lohko}`
- Palauttaa (Tunniste, tila ja viimeisin mitta-arvo ja sen aikaleima)
- jos lohkoa ei löydy palauttaa 404 ("lohkoa {lohko} ei löydy")
- `{"id": 1, "Tila": True, "lämpötila": 18,1, "aikaleima": vvvv-kk-ppT00:00:00}`

### Yksittäinen anturi

- GET `/anturit/{id}`
- Palauttaa (Tunniste(jättäisin tämän pois, koska haetaan jo tunnisteen avulla),
  lohko, tila ja mitta-arvot ajanhetkille(oletuksena 10 uusinta))
- `{"id": 1, "lohko": "A13_13", "Tila": True, [10 kpl lista/dict mitta-arvoista ja aikaleimoista]`
- jos id:tä ei löydy palauttaa 404 ("id:tä ei löydy")
- suodatus mitta-arvot tiettyjen ajankohtien välille
- `?start=206-11-01T00:00:00&end=206-11-05T23:59:59`

### Yksittäisen anturin tilamuutokset

- GET `/tila/{id}`
- Palauttaa listan kaikista anturin tilamuutoksista ajankohtineen
- jos id:tä ei löydy palauttaa 404 ("id:tä ei löydy")

### Hakee anturit tilan mukaan

- GET `/anturit?Tila=True`
- Palauttaa kaikki anturit pyydetyn tilan mukaan
- `{"id": 1, "lohko": "A13_13", "Tila": True}`

### Graafi

- GET `/tila?start=2026-11-01&end=2026-11-30`
- Palauttaa kaikki tilamuutokset, jotka sattuvat valitulle ajankohdalle.
- FrontEnd voi päättää mistä asioista haluaa graafin piirtää
- `{"id": 1, "Tila": False, "aikaleima": "2026-11-01T09:45:00"}`

### Lisätä antureita järjestelmään

- POST `/anturit`
- Sisään tulee `{"lohko": "A13_13"}`
- Anturille tulee myös uniikki id.
- Anturin tila oletuksena: true
- palauttaa luodun tietokanta-objektin, 201 Created

### Muuttaa anturin tilaa

- PUT `/anturit/{id}/tila`
- Sisään tulee `{"tila": true}`
- jos id:tä ei löydy palauttaa 404 ("id:tä ei löydy")

### Muuttaa anturin lohkoa

- PUT `/anturit/{id}/lohko`
- Sisään tulee `{"lohko": "B1_2"}`
- jos id:tä ei löydy palauttaa 404 ("id:tä ei löydy")

### Poistaa yksittäisen mittatuloksen

- DELETE `/data/{id}`
- Id on mittaustuloksen tunniste, jos ei löydy palauttaa 404 ("id:tä ei löydy")
- onnistuessa palautuu No Contet, 204

## Projektipuu

Luodaan sovellus app-kansioon, jonka alla on oma routers-hakemisto. Sieltä
löytyy jokaiselle resurssille omat endpointit omissa router-tiedodstoissaan.
Näissä ei tehdä mitään muuta kuin kutsutaan database-paketin moduuleja ja niissä
olevia funktioista

App-hakemiston alta löytyy myös database-hakemisto, jossa on kaikki
CRUD-toiminnallisuuksiin liittyvät asiat ja SQL-mallien mallit omassa
tiedostossaan.

- /app
  - /routers
    - data.py
    - anturit.py
    - tila.py
  - /database
    - models.py
    - tila_crud.py
    - anturit_crud.py
    - data_crud.py
  - main.py
  - anturi.db 

# BandAPI spec

Toteuta REST API, jolla hallinnoidaan bändejä ja bändien julkaisuja. Bändeistä
ylläpidetään tietoa ainakin niiden nimestä ja perustamisvuodesta (mikäli tämä
tieto on saatavilla). Bändillä voi olla myös julkaisuja, joista tiedetään
julkaisun nimi ja julkaisuvuosi.

## Resurssit

Näiden pohjalta rakennetaan tietokantataulut sopivilla suhteilla, Jokaisella
resurssilla on oma tietokantataulunsa.

### Band

- Nimi (pakollinen, string)
- Id (unique)
- perustamisvuosi (int)
- julkaisut (lista julkaisuja)

### Julkaisut

- Id (unique)
- Julkaisuin nimi (string)
- Julkaisuvuosi (int)
- bändi (viittauksena band.id)

## Endpointit

### Kaikki bändit

- GET `/bands`
- palauttaa listan bändejä (nimet ja uniikkitunniste)
- `[{"name": "Metallica", "id": 1}]`
- voidaan suodattaa myös nimen perusteella, kyselyparametrina
  - `?name=Metallica`

### Yksittäinen bändi

- GET `/bands/{id}`
- GET id:n perusteella
- palautuu kaikki tiedot bändistä
- `[{"name": "Metallica", "id": 1, "perustamisvuosi": 1981, "julkaisut":[{...julkaisut}]}]`

### Kaikki julkaisut

- GET `/releases`
- palautuu lista julkaisuista, bändistä tieto id ja name
  - jos ei julkaisuja, tyhjä lista
- `{[{"id": 1,"julkaisunnimi":"Kill em all", "julkaisuvuosi": 1983, "band": {"id": 1, "name": "Metallica}}]}`
- suodatus bändin id:n perusteella, kyselyparametrina
  - `?band_id = 1`

### Julkaisu tunnisteen perusteella

- GET `/releases/{id}`
- id on julkaisun tunniste
- palautuu yksittäinen julkaisu-objekti
- status code 200
- jos ei löydy, 404 ("id:tä ei löydy")
- `[{"id": 1,"julkaisunnimi":"Kill em all", "julkaisuvuosi": 1983, "band": {"id": 1, "name": "Metallica}}]`

### Bändin luominen

- POST `/bands`
- sisään tulee `{"name": "ZZ Top", "perustamisvuosi": 1969}`
  - perustamisvuosi vapaaehtoinen
- palauttaa luodun tietokanta-objektin, 201 Created

### Julkaisun luominen

- POST `/releases`
- sisään tulee
  `{"julkaiusnnimi": "Eliminator", "julkaisuvuosi": , "band_id": 2}`
- palauttaa luodun tietokanta-objektin, 201 Created

### Julkaisun poistaminen

- DELETE `/releases/{id}`
- id on julkaisun tunniste, jos ei löydy palauttaa 404 ("id:tä ei löydy")
- onnistuessa palautuu No Contet, 204

## Projektipuu

Luodaan sovellus app-kansioon, jonka alla on oma routers-hakemisto. Sieltä
löytyy jokaiselle resurssille omat endpointit omissa router-tiedodstoissaan.
Näissä ei tehdä mitään muuta kuin kutsutaan database-paketin moduuleja ja niissä
olevia funktioista

App-hakemiston alta löytyy myös database-hakemisto, jossa on kaikki
CRUD-toiminnallisuuksiin liittyvät asiat ja SQL-mallien mallit omassa
tiedostossaan.

- /app
  - /routers
    - releases.py
    - band.py
  - /database
    - models.py
    - releases_crud.py
    - bands_crud.py
