# AI:n käyttö lopputyössä

## 12.11.2026

### aikaleiman suodatus

- Kysyin kuinka suodatetaan listaa aikaleiman perusteella anturi kyselyssä.
- " Teen AnturiAPI Sovelluksen backendiä. FastAPIlla, pythonilla ja SQLitellä.
  käytän SQModelia. yksi endpoint on yksittäisen anturin hakeminen idn
  perusteella: GET `/anturit/{id}` sieltä palautuu tunniste, lohko mihin anturi
  kuuluu, anturin tila(true/false), ja lista jossa 10 uusinta mitta-arvoa ja
  aikaleimat. Sitten pitäisi voida suodattaa listaa näyttämään mitta-arvot
  valittujen ajankohtien välistä. kuinka tämä tehdään? "
- Otin vastauksen käyttöön `?start=2026-11-01T00:00:00&end=2026-11-05T23:59:59`

### graafin virhetilanteista

- Kysyin: "miten tämän voisi tulkita tai minkälaisen endpointin rakentaa?
  "Sovellus näyttää graafin virhetilantenteiden esiintymisajankohdista""
- Sain ajatusta erilaisista vaihtoehdoista.
- Kysyin: "jos laitan backendin palauttamaan listan kaikista tilamuutoksista,
  voiko front end valita tekeekö graafin error vai up tiloista?"
- Sain vahvistusta ajatuksiini ja päätin käyttää pelkkää aikaleima suodatusta ja
  frontend saa tehdä sellaisen graafin tiedoista kuin haluaa.

### mittaustuloksen poistaminen

- kysyin: "Yksi endpoint on yhden mittatuloksen poistaminen. Ajattelin että
  anturien lähettämät mittatulokset: data on yksi resurssi. Sinne tulee
  lämpötila yhden desimaalin tarkkuudella, aikaleima sekä anturin id. miten
  luoda järkevästi yhden tuloksen poistava endpoint"
- Vastauksen perusteella lisäsin jokaiselle mittaustulokselle oman id:n, jotta
  poistaminen on helppoa ja turvallista.

### database/models.py

- Koodi copilotin tekemä kirjoittamani spectin perusteella, minun tarkistama ja
  muokkaama.

### routers/sensor.py

- Koodi copilotin kirjoittama antamieni endpointien avulla, minun tarkistama ja
  muokkaama.

### database/sensor_crud.py

- Koodi copilotin kirjoittama, minun tarkistama ja muokkaama.

### sensorien simulointi

- "ohjeistuksen mukaan anturit lähettävät ohjelmaan dataa eli lämpötiloja ja
  aikaleimoja tasaisin väliajoin. kuinka demoan tämän ohjelmassani? "

- Ai kirjoitti minulle tiedoston `sensor_simulator.py`

- Tiedosto ei ollut ihan järkevät, muokattiin sitä yhdessä Copilotin kanssa.

## 27.11.2026

### database/status_crud.py

- Koodi copilotin kirjoittama, minun tarkastama ja muokkaama.

## 30.11.2026

### virheiden etsintä

- Käytin copilotia etsimään koodistani virheitä. Selvisi, että
  routeres/status.py tiedostossa polku "/graph" täytyy olla ennen "/{sensor_id}"
  polkua
