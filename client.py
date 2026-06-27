import requests
import time

API_URL = "http://127.0.0.1:8000/api/reports"

def main():
    print("--- Klient Systemu Raportowego ---")
    payload = {"year": 2023, "department": "Sales"}
    
    print("Wysyłam żądanie wygenerowania raportu...")
    response = requests.post(API_URL, json=payload)
    response_data = response.json()
    
    task_id = response_data.get("task_id")
    print(f"Otrzymano Task ID: {task_id}")
    
    status_url = f"{API_URL}/{task_id}"
    while True:
        status_response = requests.get(status_url)
        status_data = status_response.json()
        
        state = status_data.get("status")
        
        if state == "SUCCESS":
            print("\n Zadanie zakończone sukcesem!")
            print(f"Wynik: {status_data.get('result')}")
            break
        elif state == "FAILURE":
            print("\n Błąd podczas wykonywania zadania.")
            break
        else:
            progress = status_data.get('progress', 0)
            print(f"Status: {state}... (Postęp: {progress}%)")
            time.sleep(2)

if __name__ == "__main__":
    main()