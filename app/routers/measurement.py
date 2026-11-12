"""
Endpointit

Kaikki anturit
    GET /anturit
    - suodatus tilan perusteella
    - `/anturit?Tila=True`
Anturit lohkon perusteella
    GET /anturit/{lohko}
Yksittäinen anturi
    GET /anturi/{id}
    - suodatus mitta-arvot tiettyjen ajankohtien välille
    - `?start=206-11-01T00:00:00&end=206-11-05T23:59:59`
Lisää anturi
    POST /anturi
    {"lohko": "lohko"}
Päivitä anturin tila
    PUT /anturi/{id}
    {"tila": true}
Päivitä anturin lohko
    PUT /anturi/{id}
    {"lohko": "lohko"}
"""