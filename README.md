# System do asynchronicznego generowania raportów

Stos technologiczny: **FastAPI + Celery + Redis + Docker**.

## Wymagania wstępne
* Zainstalowany **Docker** oraz **Docker Compose**.
* Zainstalowany **Python 3.10+**.

---

## 1. Uruchomienie infrastruktury serwerowej (Docker)
Wszystkie komponenty serwerowe (API, Worker, Broker) są skonteneryzowane. 

Aby uruchomić system, otwórz terminal w głównym folderze projektu i wpisz:
```bash
docker compose up --build
```


## 2. Utworzenie i aktywacja środowiska wirtualnego
```bash
python -m venv venv
.\venv\Scripts\Activate.ps1
```

(dla Linuxa **source venv/bin/activate**)

```bash
pip install requests
```

## 3. Symulacja działania

```bash
python client.py
```

```bash
python multi_client.py
```

## 4. Zatrzymywanie systemu

```bash
docker compose down
```
