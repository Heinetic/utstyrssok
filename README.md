# Utstyrssøk

Liten Python-webapp (Flask) der brukeren kan søke i 15 fiktive utstyrsposter og filtrere på kategori.

- Søket ser i navn og beskrivelse, uavhengig av store og små bokstaver.
- Treff i navnet vises før treff som bare er i beskrivelsen.
- Hvis ingenting passer, vises en melding.

**Laget av:** (skriv navnene deres her)

**Lenke til appen:** (lim inn lenken fra W3Schools Spaces)

## Kjøre lokalt

```
pip install -r requirements.txt
python app.py
```

Åpne adressen som vises i terminalen (vanligvis http://127.0.0.1:5000).

## Filer

- `utstyr.py` – de 15 postene og funksjonen `sok(utstyr, sokeord, kategori)`
- `app.py` – Flask-appen
- `templates/index.html` – nettsiden
- `test_sok.py` – automatiske tester (`python -m unittest`)

## Testnotat

**Test utført av:** (navn på medelevene)

**Testen (fra oppgaven):**
1. Søk etter `MUS`. «Trådløs mus» skal komme før «Tastaturpakke».
2. Velg kategorien «Tilbehør» og søk igjen. Samme to treff i samme rekkefølge.
3. Velg «Nettverk» og søk etter `mus`. Meldingen om null treff skal vises.

**Før endringen:** (hva skjedde da medelevene testet?)

**Endringen vi gjorde:** (hva endret dere i koden, og hvorfor?)

**Etter endringen:** (hva skjedde da dere gjentok samme test?)

## Hvordan vi sjekket et KI-forslag

(Skriv 2–4 setninger: hva ba dere KI om, hva foreslo KI, hvordan sjekket dere at det stemte, og om dere endret noe.)
