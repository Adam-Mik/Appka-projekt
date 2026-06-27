from celery import Celery
import time

celery_app = Celery(
    'report_worker',
    broker='redis://redis:6379/0',
    backend='redis://redis:6379/0'
)

@celery_app.task(bind=True)
def generate_report_task(self, year: int, department: str):
    """
    Symulacja zadania generowania raportu.
    """
    print(f"Rozpoczynam generowanie raportu za rok {year} dla działu {department}...")
    
    for i in range(1, 11):
        time.sleep(1)
        self.update_state(state='PROCESSING', meta={'progress': i * 10})
        
    print("Raport wygenerowany!")
    return {"status": "success", "file_url": f"https://example.com/reports/{year}_{department}_report.pdf"}