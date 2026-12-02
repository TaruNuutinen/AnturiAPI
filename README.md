# Backend ohjelmointi lopputyö: AnturiAPI

AnturiApi on FastAPIlla toteutettu REST API, joka on tarkoitettu tehdashallin
lämpötila-anturidatan keräämiseen.

## Asennus

Sovelluksen käyttöä varten on asennettava seuraavat:

- python 3.13
- virtuaaliympäristö .venv
- FastAPI ja riippuvuudet löytyvät tiedotosta requirements.txt
- tietokantana SQLite, ei vaadi erillistä asennusta

## Käynnistys

- aktivoi .venv
- käynnistä ohjelma kehitys tilassa (fastapi dev app/main.py)
- käynnistä anturi simulaattori, joka simuloi antureiden lämpötilojen lähetystä
  (python sensor_simulator.py)
- Testaa apikutsut dokumentaatiosta http://localhost:8000/docs
