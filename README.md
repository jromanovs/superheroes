# superheroes

<https://jromanovs.github.io/superheroes/> shows `index.html`, the static page.

Built with Bootstrap 6.0.0-alpha.2 and Bootstrap Icons 1.13.2 from the
jsDelivr CDN: grid, cards, nav pills, badges, icons and utility classes. No
ready-made theme: the comic look is a custom theme set through Bootstrap CSS
variables.

## Flask

The folder `myproject` holds two Flask applications, `hello.py` and
`superheroes.py`:

- `hello.py`: the hello world application from the Flask quickstart.
- `superheroes.py`: the same page served by Flask. The five heroes are data
  in this file.
- `heroes.py`: the blueprint `heroes`. It gives every hero a page of its own
  (`/heroes/spider-man`) and the list of heroes to every template. An
  address with the hero's other name (`/heroes/alias/peter-parker`) redirects
  to the hero's page.
- `templates/heroes/`: `layout.html` is the shared design, `card.html` the
  card of one hero; `all.html` and `one.html` are the two pages built from
  them.

```sh
cd myproject
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
flask --app superheroes run
```

`flask --app hello run` starts the hello world application instead.
