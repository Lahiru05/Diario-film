from flask import Flask, render_template, request, redirect
from database import crea_tabella, leggi_film, aggiungi_film, elimina_film, cerca_genere
from file_helper import film_migliore, calcola_media

app = Flask(__name__)
crea_tabella()

@app.route("/")
def home():
    lista = leggi_film()
    return render_template(
        "index.html",
        film=lista,
        media=calcola_media(lista),
        migliore=film_migliore(lista),
    )

@app.route("/aggiungi", methods=["POST"])
def aggiungi():
    titolo = request.form["titolo"]
    genere = request.form["genere"]
    voto = int(request.form["voto"])
    aggiungi_film(titolo, genere, voto)
    return redirect("/")

@app.route("/elimina/<int:id>", methods=["POST"])
def elimina(id):
    elimina_film(id)
    return redirect("/")

@app.route("/cerca")
def cerca():
    genere = request.args.get("genere")
    lista = cerca_genere(genere)
    return render_template(
        "index.html",
        film=lista,
        media=calcola_media(lista),
        migliore=film_migliore(lista),
    )

if __name__ == "__main__":
    app.run(debug=True)