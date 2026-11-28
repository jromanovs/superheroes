# superheroes

<https://jromanovs.github.io/superheroes/>

Built with Bootstrap 6.0.0-alpha.2 and Bootstrap Icons 1.13.2 from the
jsDelivr CDN: grid, cards, nav pills, badges, icons and utility classes. No
ready-made theme: the comic look is a custom theme set through Bootstrap CSS
variables.

## Flask

The folder `myproject` holds two Flask applications:

- `hello.py`: the hello world application from the Flask quickstart;
- `superheroes.py`: the same page served by Flask. The five heroes are data
  in `superheroes.py`, the cards are built by the template
  `templates/superheroes.html`.

```sh
cd myproject
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
flask --app superheroes run
```
