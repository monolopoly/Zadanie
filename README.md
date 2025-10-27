# Zadanie

Projekt Django + DRF do zarządzania zadaniami.

## Funkcjonalności

- Zarządzanie zadaniami:
  - Lista zadań (`GET /zadanie/tasks/`)
  - Szczegóły zadania (`GET /zadanie/tasks/{id}/`)
  - Tworzenie (`POST /zadanie/tasks/`)
  - Aktualizacja (`PATCH /zadanie/tasks/{id}/`)
  - Usuwanie (`DELETE /zadanie/tasks/{id}/`)
  - Historia zmian (`GET /zadanie/tasks/{id}/history/`, `GET /zadanie/tasks/history_all/`)

Zrezygnowałam z rejestracji/logowania uzytkowników oraz z uprawnień.

## Instalacja

```bash
# Klonowanie repozytorium
git clone https://github.com/monolopoly/Zadanie.git
cd Zadanie

# Przygotowanie środowiska
python -m venv .venv
source ./.venv/bin/activate

# Pakiety
pip install -r requirements.txt

# Uruchomienie aplikacji i serwera bazy danych
docker compose up --build
```

## Zadania - przyklady curl

```bash
# Tworzenie zadania
curl -X POST http://localhost:8000/zadanie/tasks/ \
-H "Content-Type: application/json" \
-d '{"nazwa": "Code refactor"}'

# Tworzenie zadania z przypisanym opisem i statusem
curl -X POST http://localhost:8000/zadanie/tasks/ \
-H "Content-Type: application/json" \
-d '{"nazwa": "Assigned Task","opis": "Opis zadania","status": "W_TOKU"}'

#Edycja zadania
curl -X PATCH http://localhost:8000/zadanie/tasks/2/ \
-H "Content-Type: application/json" \
-d '{"status": "ROZWIAZANY"}'

# Usuwanie zadania
curl -X DELETE http://localhost:8000/zadanie/tasks/2/

#Listowanie zadan
curl http://localhost:8000/zadanie/tasks/

#Pobieranie szczegolow zadania
curl http://localhost:8000/zadanie/tasks/1/

#Snapshot zadania w okreslonym momencie
curl http://localhost:8000/zadanie/tasks/1/?as_of=2025-10-24T15:52:23.997522Z

#Filtrowanie zadan: nieprzypisane
curl http://localhost:8000/zadanie/tasks/?unassigned=true

#Filtrowanie zadan: nowe
curl http://localhost:8000/zadanie/tasks/?status=NOWY

#Filtrowanie zadan: nazwa zawiera "tas"
curl http://localhost:8000/zadanie/tasks/?nazwa=tas

#Historia: wszystkie zadania
curl http://localhost:8000/zadanie/tasks/history_all/

#Historia: zadanie o id = 1
curl http://localhost:8000/zadanie/tasks/1/history/
```

## Testy
Projekt używa pytest i pytest-django.
Uruchamianie testów:

```bash
pytest
```

## Baza danych
PostgreSQL Konfiguracja w docker-compose.yml

## Gunicorn
Projekt używa Gunicorn jako serwera WSGI do uruchamiania aplikacji Django w trybie produkcyjnym lub developerskim.
