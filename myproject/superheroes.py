from flask import Flask, render_template

from heroes import heroes_bp

app = Flask(__name__)

HEROES = [
    {
        "name": "Superman",
        "alias": "Clark Kent",
        "hue": "#4d9bff",
        "icon": "shield-shaded",
        "story": "The last son of the planet Krypton, raised on a farm in Kansas. By day he is a reporter, the rest of the time he guards the city of Metropolis.",
        "powers": "Flight, great strength, heat vision, X-ray vision",
        "weakness": "Kryptonite",
        "year": 1938,
    },
    {
        "name": "Batman",
        "alias": "Bruce Wayne",
        "hue": "#9aa3b5",
        "icon": "moon-stars-fill",
        "story": "A rich man from Gotham City who lost his parents as a child and trained himself to fight crime. He has no superpowers at all.",
        "powers": "Detective skills, martial arts, gadgets",
        "weakness": "He is an ordinary human",
        "year": 1939,
    },
    {
        "name": "Wonder Woman",
        "alias": "Diana Prince",
        "hue": "#ff5d73",
        "icon": "star-fill",
        "story": "An Amazon princess from the hidden island of Themyscira. She left home to bring peace to the world of people.",
        "powers": "Strength, speed, the Lasso of Truth",
        "weakness": "Her trust in people",
        "year": 1941,
    },
    {
        "name": "Spider-Man",
        "alias": "Peter Parker",
        "hue": "#ff7a3d",
        "icon": "spider",
        "story": "A student from New York bitten by a radioactive spider. He learned the hard way that great power brings great responsibility.",
        "powers": "Wall-crawling, spider-sense, agility, web-shooters",
        "weakness": "His double life puts his family and friends in danger",
        "year": 1962,
    },
    {
        "name": "Iron Man",
        "alias": "Tony Stark",
        "hue": "#5fd0a8",
        "icon": "cpu-fill",
        "story": "An inventor and the head of Stark Industries. He built a suit of armour to escape captivity and went on to defend the world in it.",
        "powers": "Armoured suit: flight, strength, repulsor beams",
        "weakness": "Without the suit he is an ordinary human",
        "year": 1963,
    },
]

app.config["HEROES"] = HEROES
app.register_blueprint(heroes_bp)


@app.route("/")
def home():
    return render_template("heroes/all.html")
