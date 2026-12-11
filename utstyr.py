"""Data og søkefunksjon for Utstyrssøk."""

UTSTYR = [
    {"navn": "Trådløs mus", "kategori": "Tilbehør", "beskrivelse": "Mus med USB-mottaker og lang batteritid"},
    {"navn": "Tastaturpakke", "kategori": "Tilbehør", "beskrivelse": "Tastatur i full størrelse med mus i samme pakke"},
    {"navn": "USB-hub", "kategori": "Tilbehør", "beskrivelse": "Fire ekstra USB-porter til bærbar PC"},
    {"navn": "Headset", "kategori": "Tilbehør", "beskrivelse": "Hodetelefoner med mikrofon til nettmøter"},
    {"navn": "Svitsj 8 porter", "kategori": "Nettverk", "beskrivelse": "Kobler sammen enheter i et lokalt nettverk"},
    {"navn": "Ruter", "kategori": "Nettverk", "beskrivelse": "Gir trådløst nett og kobler hjemmenettet til internett"},
    {"navn": "Nettverkskabel 5 m", "kategori": "Nettverk", "beskrivelse": "Cat6-kabel for kablet tilkobling"},
    {"navn": "Aksesspunkt", "kategori": "Nettverk", "beskrivelse": "Utvider det trådløse dekningsområdet"},
    {"navn": "Skjerm 24 tommer", "kategori": "Skjerm", "beskrivelse": "Full HD-skjerm med HDMI-inngang"},
    {"navn": "Skjermarm", "kategori": "Skjerm", "beskrivelse": "Justerbar arm som frigjør plass på pulten"},
    {"navn": "Bærbar PC", "kategori": "Datamaskiner", "beskrivelse": "Lett PC med 16 GB minne og SSD"},
    {"navn": "Stasjonær PC", "kategori": "Datamaskiner", "beskrivelse": "Kraftig maskin for programmering og video"},
    {"navn": "Mini-PC", "kategori": "Datamaskiner", "beskrivelse": "Liten og strømsparende maskin"},
    {"navn": "Ekstern harddisk 1 TB", "kategori": "Lagring", "beskrivelse": "Bærbar disk for sikkerhetskopi"},
    {"navn": "USB-minnepinne 64 GB", "kategori": "Lagring", "beskrivelse": "Liten lagringsenhet for å flytte filer"},
]


def kategorier(utstyr):
    """Returnerer en sortert liste med unike kategorier."""
    return sorted({post["kategori"] for post in utstyr})


def sok(utstyr, sokeord, kategori="Alle"):
    """Søker i navn og beskrivelse (uavhengig av store/små bokstaver).

    Treff i navnet kommer før treff som bare er i beskrivelsen.
    Kategorifilteret kan være "Alle" eller navnet på en kategori.
    """
    ord_ = sokeord.strip().lower()
    treff_i_navn = []
    treff_i_beskrivelse = []

    for post in utstyr:
        if kategori != "Alle" and post["kategori"] != kategori:
            continue
        if ord_ in post["navn"].lower():
            treff_i_navn.append(post)
        elif ord_ in post["beskrivelse"].lower():
            treff_i_beskrivelse.append(post)

    return treff_i_navn + treff_i_beskrivelse
