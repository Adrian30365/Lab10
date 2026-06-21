#!/usr/bin/env python
"""Narzędzie wiersza poleceń Django do zadań administracyjnych."""
import os
import sys


def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'szkolenia.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Nie udało się zaimportować Django. Czy na pewno jest zainstalowane "
            "i dostępne w zmiennej PYTHONPATH? Czy aktywowano środowisko wirtualne?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
