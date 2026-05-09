# my_scientific_club / scientific_app

Django MVT-applicatie voor opdracht 3 (ESB - Data & Application Integration).

## Bedrijfseconomische formule: Samengestelde Interest

```
A = P * (1 + r/100) ^ t
I = A - P
```

| Symbool | Betekenis              | Type      |
|---------|------------------------|-----------|
| P       | Hoofdsom (EUR)         | Input     |
| r       | Jaarlijkse rentevoet % | Input     |
| t       | Looptijd (jaren)       | Input     |
| A       | Eindbedrag (EUR)       | **Output** |
| I       | Totale interest (EUR)  | **Output** |

Inputs >= 2, outputs >= 2 -> voldoet aan de opdracht.

## MVT-mapping

- **Model** -> `scientific_app/models.py` (`InvestmentCalculation`, SQLite)
- **View**  -> `scientific_app/views.py` (`index`, formule + DB write)
- **Template** -> `scientific_app/templates/scientific_app/index.html`

## Setup

```bash
python -m venv myworld
myworld\Scripts\activate
pip install Django

cd my_scientific_club
python manage.py migrate
python manage.py runserver
```

Open daarna `http://127.0.0.1:8000/scientific_app/`.

(De root `http://127.0.0.1:8000/` is enkel admin - dezelfde structuur als MySportApp.)

## Bestanden

- `compound_interest.py` - standalone Python-script (stap 1, vóór Django)
- `my_scientific_club/` - Django project
- `my_scientific_club/scientific_app/` - app met views/models/urls/templates
