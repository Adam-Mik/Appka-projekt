from fastapi import FastAPI
from pydantic import BaseModel
from .worker import generate_report_task, celery_app
from celery.result import AsyncResult

app = FastAPI()

class ReportRequest(BaseModel):
    year: int
    department: str

@app.post("/api/reports")
def request_report_generation(request: ReportRequest):
    task = generate_report_task.delay(request.year, request.department)
    return {
        "message": "Zadanie przyjęte do realizacji",
        "task_id": task.id
    }

@app.get("/api/reports/{task_id}")
def get_report_status(task_id: str):
    task_result = AsyncResult(task_id, app=celery_app)
    
    response = {
        "task_id": task_id,
        "status": task_result.state,
    }
    
    if task_result.state == 'PROCESSING':
        response['progress'] = task_result.info.get('progress', 0)
    elif task_result.state == 'SUCCESS':
        response['result'] = task_result.result
    elif task_result.state == 'FAILURE':
        response['error'] = str(task_result.info)
        
    return response