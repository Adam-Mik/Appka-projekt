import requests
import time
from concurrent.futures import ThreadPoolExecutor

API_URL = "http://127.0.0.1:8000/api/reports"

def simulate_client(client_id):
    print(f"[Klient {client_id}] Wysyłam żądanie wygenerowania raportu...")
    payload = {"year": 2020 + client_id, "department": f"Dział_{client_id}"}
    
    response = requests.post(API_URL, json=payload)
    task_id = response.json().get("task_id")
    print(f"[Klient {client_id}] Otrzymano Task ID: {task_id}. Rozpoczynam odpytywanie...")
    
    status_url = f"{API_URL}/{task_id}"
    while True:
        status_response = requests.get(status_url)
        status_data = status_response.json()
        state = status_data.get("status")
        
        if state == "SUCCESS":
            print(f"[Klient {client_id}] Zakończone sukcesem! URL: {status_data.get('result').get('file_url')}")
            break
        elif state == "FAILURE":
            print(f"[Klient {client_id}] Błąd podczas wykonywania zadania.")
            break
        else:
            progress = status_data.get('progress', 0)
            print(f"[Klient {client_id}] Status: {state}... (Postęp: {progress}%)")
        
        time.sleep(2)

def main():
    liczba_klientow = 5
    print(f"--- Uruchamiam symulację dla {liczba_klientow} klientów jednocześnie ---")
    
    with ThreadPoolExecutor(max_workers=liczba_klientow) as executor:
        for i in range(1, liczba_klientow + 1):
            executor.submit(simulate_client, i)
            
    print("--- Symulacja zakończona ---")

if __name__ == "__main__":
    main()