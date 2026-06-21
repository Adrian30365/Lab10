# System szkoleniowy — Django (Lab 25–29)

Projekt zaliczeniowy z przedmiotu *Nowoczesne Aplikacje Internetowe*.
System zarządzania ofertą szkoleń: panel publiczny, panel zarządzania, rejestracja uczestników oraz endpointy API.

## Wymagania
- Python 3.10+
- Django 5.x

## Szybki start (skrypt automatyczny)

Skrypt wykonuje wszystkie kroki naraz: środowisko, zależności, migracje, dane startowe, konto administratora i uruchomienie serwera.

```bash
# Windows:
start.bat

# Linux/Mac:
./start.sh
```

Przy pierwszym uruchomieniu skrypt poprosi o dane konta administratora. Kolejne uruchomienia pomijają inicjalizację bazy (flaga `db_initialized.flag`).

## Instalacja ręczna

```bash
# 1. Środowisko wirtualne
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 2. Zależności
pip install -r requirements.txt

# 3. Migracje (utworzenie bazy SQLite)
python manage.py makemigrations
python manage.py migrate

# 4. Konto administratora
python manage.py createsuperuser

# 5. (opcjonalnie) Dane startowe
python manage.py loaddata fixtures/dane_startowe.json

# 6. Uruchomienie serwera
python manage.py runserver
```

## Adresy

### Aplikacje
| Adres | Opis |
|---|---|
| `/admin/` | panel administracyjny |
| `/offer/` | publiczna lista kategorii |
| `/offer/<id>/` | szkolenia w kategorii |
| `/offer/<id>/course/<id>/` | opis szkolenia |
| `/offer-mng/` | panel zarządzania (tylko zalogowani) |
| `/register/` | formularz rejestracji |

### Endpointy API
| Adres | Tryb | Format |
|---|---|---|
| `/formTemplates` | odczyt | JSON (z pliku) |
| `/messageTemplates?name=welcome` | odczyt | HTML (z BD) |
| `/categories` | odczyt | JSON (hardcoded) |
| `/courses` | odczyt | JSON (z BD) |
| `/registers` | odczyt | JSON (z BD) |
| `/register/<id>` | odczyt | JSON (z BD) |

### QuerySet (Lab 29) — parametry endpointu `/courses`
- filtrowanie: `?category=2`
- dopasowanie do wzorca: `?q=python`
- sortowanie: `?sort=price` lub `?sort=-price`
- ograniczanie liczby rekordów: `?limit=5`
- łączenie: `/courses?category=2&sort=-price&limit=3&q=django`

## Struktura aplikacji
- `offer_public` — modele `Category`, `Course` + widoki publiczne
- `offer_panel` — panel zarządzania (formularze, listy)
- `register` — model `Registration` + formularz rejestracji
- `api` — endpointy API + model `MessageTemplate`
