from flask import Blueprint, render_template, redirect, url_for

superheroes_bp = Blueprint("superheroes", __name__)

@superheroes_bp.route("/")
def superheroes():
    return render_template("index.html")

@superheroes_bp.route("/superman")
def superman():
    return render_template("superman.html")

@superheroes_bp.route("/hero/<name>")
def hero(name):
    if name == "superman":
        return redirect(url_for("superheroes.superman"))
    else:
        return "Superhero page not found", 404