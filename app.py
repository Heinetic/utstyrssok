from flask import Flask, render_template, request

from utstyr import UTSTYR, kategorier, sok

app = Flask(__name__)


@app.route("/")
def forside():
    sokeord = request.args.get("q", "")
    valgt_kategori = request.args.get("kategori", "Alle")
    har_sokt = "q" in request.args

    treff = sok(UTSTYR, sokeord, valgt_kategori) if har_sokt else []

    if har_sokt and not treff:
        melding = f'Ingen treff på "{sokeord}" i kategorien {valgt_kategori}.'
    else:
        melding = ""

    return render_template(
        "index.html",
        sokeord=sokeord,
        valgt_kategori=valgt_kategori,
        kategorier=kategorier(UTSTYR),
        treff=treff,
        har_sokt=har_sokt,
        melding=melding,
    )


if __name__ == "__main__":
    app.run(debug=True)
