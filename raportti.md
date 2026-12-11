# AnturiAPI

Toteutin tämän RestAPI-sovelluksen kerrosarkkitehtuuri periaatteella, pythonia
ja FastAPIa käyttäen.

## Miksi päädyin käyttämiini resursseihin?

Minulla on resursseina anturi(sensor), tila(status) ja mittatulos(measurement).
Lisäksi olisin voinut ottaa omaksi resurssiksi lohkon, mutta loppujen lopuksi
lohkolla ei ollut paljoa omia toiminnallisuuksia, joten otin sen
anturi-resurssin yhteyteen. Tilasta ja mittatuloksista halusin omat resurssit,
koska halusin tehdä niille omat tietokanta taulut. Mielestäni tämä helpotti
niiden käsittelyä ja sain aikaleimat sinne järkevästi. Mittaustulokset ja
statukset omissa tauluissaan helpotttaa tarvittavien tietojen hakemista. Näistä
tauluista oli myös helppo saada esimerkiksi listoja anturi-olioille. Jos
tulevaisuudessa anturit lähettäisivät muutakin dataa kuin lämpötiloja, jossain
vaiheessa olisi hyvä miettiä, pitääkö ne kaikki saman mittatulos-resurssin alla
vai lähteekö jakamaan useampaan resurssiin.

## Mikä ohjasi endpointien polkusuunnittelua?

Kirjoitin kaikki ohjelmaan vaaditut toiminnot ylös. Jaottelin toiminnot
resurssien mukaan endpointeiksi. Mielestäni tekemäni polkusuunnitelma on
looginen ja helposti luettava. Jos tulevaisuudessa lohkoille tulee lisää
toiminnallisuuksia, ne kannattaisi eriyttää omaan haaraansa anturi-resurssista.

## Mitä opin työtä tehdessä?

Opin paljon. Isoimpia oppeja oli tekstin pohjalta vaatimusten ymmärtäminen ja
niiden pohjalta Specsin luonti. Opin tekoälyn hyödyntämistä; minkälaisia ohjeita
kannattaa antaa, jotta vastaus on sellainen kuin haluan. Opin missä
järjestyksessä ohjelmaa kannattaa lähteä toteuttamaan. Opin toiminnallisuuden
testaamista ja virheiden löytämistä. Käytin oppimisen tukena myö tekoälyä.
Pyysin selittämään miksi asiat tehdään näin, eikä jollain toisella tavalla. Opin
taas tai paremminkin tämä työ muistutteli mieleen kuinka versionhallinta sujuu.
Opin viemään käytäntöön opintojaksolla opitun teorian. Olen selaillut paljon
opintojakson materiaalia, esimerkki koodeja ja luento kalvoja. Opin miten
helppoa ja antoisaa RestAPIn tekeminen FastAPIlla on. Jäin miettimään, pitäisikö
ohjelma olla tehty täysin samoilla nimillä, kuin spec.mdssä olen määritellyt.
Olisi ollut hauska opetella ja rakennella vielä testit ohjelmalle.
