from fastapi import FastAPI
from app.tasks import start_tasks
from app.routers import event_router
from app.utils.keyboard_listener import keyboard_listener
import threading
from app.config import DEVICE_ID

app = FastAPI(
    title="IoT Server",
    description="Simulates heart rate, temperature, location, fall & risk events.",
    version="1.0.0"
)
app.include_router(event_router.router)

# FastAPI 시작 이벤트
@app.on_event("startup")
def on_startup():
    print("FastAPI IoT Simulator started.")

    start_tasks()
    print("Schedulers activated (heart rate, temperature, location).")
    
    threading.Thread(target=keyboard_listener, daemon=True).start()
    print("Keyboard listener activated.")

# FastAPI 종료 이벤트
@app.on_event("shutdown")
def on_shutdown():
    print("IoT Simulator shutting down...")

# 헬스 체크 엔드포인트
@app.get("/")
def root():
    return {
        "message": "IoT Simulator Running",
        "deviceId": DEVICE_ID,
        "endpoints": [
            "/event/fall",
            "/event/risk",
        ]
    }
