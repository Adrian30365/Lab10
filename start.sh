#!/usr/bin/env bash
# ====== Skrypt startowy - system szkoleniowy (Linux/Mac) ======
set -e
echo "=== System szkoleniowy Django - uruchamianie ==="

# 1. Środowisko wirtualne
if [ ! -d "venv" ]; then
    echo "[1/5] Tworzenie środowiska wirtualnego..."
    python3 -m venv venv
else
    echo "[1/5] Środowisko wirtualne już istnieje."
fi

source venv/bin/activate

# 2. Zależności
echo "[2/5] Instalacja zależności..."
pip install -r requirements.txt --quiet

# 3. Migracje
echo "[3/5] Migracje bazy danych..."
python manage.py makemigrations
python manage.py migrate

# 4. Dane startowe + superuser (tylko przy pierwszym uruchomieniu)
if [ ! -f "db_initialized.flag" ]; then
    echo "[4/5] Ładowanie danych startowych..."
    python manage.py loaddata fixtures/dane_startowe.json
    echo ""
    echo "Tworzenie konta administratora - podaj dane:"
    python manage.py createsuperuser
    touch db_initialized.flag
else
    echo "[4/5] Baza już zainicjalizowana - pomijam dane startowe."
fi

# 5. Uruchomienie serwera
echo "[5/5] Uruchamianie serwera na http://127.0.0.1:8000/"
python manage.py runserver
