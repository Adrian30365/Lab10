@echo off
REM ====== Skrypt startowy - system szkoleniowy (Windows) ======
echo === System szkoleniowy Django - uruchamianie ===

REM 1. Srodowisko wirtualne
if not exist venv (
    echo [1/5] Tworzenie srodowiska wirtualnego...
    python -m venv venv
) else (
    echo [1/5] Srodowisko wirtualne juz istnieje.
)

call venv\Scripts\activate.bat

REM 2. Zaleznosci
echo [2/5] Instalacja zaleznosci...
pip install -r requirements.txt --quiet

REM 3. Migracje
echo [3/5] Migracje bazy danych...
python manage.py makemigrations
python manage.py migrate

REM 4. Dane startowe + superuser (tylko przy pierwszym uruchomieniu)
if not exist db_initialized.flag (
    echo [4/5] Ladowanie danych startowych...
    python manage.py loaddata fixtures/dane_startowe.json
    if errorlevel 1 (
        echo BLAD: Nie udalo sie zaladowac danych startowych. Przerywam.
        pause
        exit /b 1
    )
    echo.
    echo Tworzenie konta administratora - podaj dane:
    python manage.py createsuperuser
    echo. > db_initialized.flag
) else (
    echo [4/5] Baza juz zainicjalizowana - pomijam dane startowe.
)

REM 5. Uruchomienie serwera
echo [5/5] Uruchamianie serwera na http://127.0.0.1:8000/
python manage.py runserver
