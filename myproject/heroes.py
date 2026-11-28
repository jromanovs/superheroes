from flask import Blueprint, abort, current_app, redirect, render_template, url_for

heroes_bp = Blueprint("heroes", __name__, url_prefix="/heroes")


def slug(name):
    return name.lower().replace(" ", "-")


heroes_bp.add_app_template_filter(slug)


@heroes_bp.app_context_processor
def roster():
    return {"heroes": current_app.config["HEROES"]}


@heroes_bp.route("/<name>")
def page(name):
    for number, hero in enumerate(current_app.config["HEROES"], start=1):
        if slug(hero["name"]) == name:
            return render_template("heroes/one.html", hero=hero, number=number)
    abort(404)


@heroes_bp.route("/alias/<alias>")
def unmask(alias):
    for hero in current_app.config["HEROES"]:
        if slug(hero["alias"]) == alias:
            return redirect(url_for("heroes.page", name=slug(hero["name"])))
    abort(404)
