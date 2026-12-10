from flask import Flask, render_template, request
from ceaser import encrypt

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    resultat = None
    if request.method == "POST":
        tekst = request.form["tekst"].lower()
        resultat = encrypt(tekst, 3)

    return render_template("index.html", resultat=resultat)
