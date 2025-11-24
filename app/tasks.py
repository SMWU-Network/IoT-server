from apscheduler.schedulers.background import BackgroundScheduler
from app.services.heart_rate_service import send_heart_rate
from app.services.temperature_service import send_temperature
from app.services.location_service import send_location


scheduler = BackgroundScheduler()


def start_tasks():
    # 심박수/체온/위치 전송 스케줄러

    if scheduler.running:
        return

    scheduler.add_job(send_heart_rate, "interval", seconds=5)     # 5초마다 심박수 전송
    scheduler.add_job(send_temperature, "interval", seconds=30)   # 30초마다 체온 전송
    scheduler.add_job(send_location, "interval", seconds=10)      # 10초마다 위치 전송

    scheduler.start()
    print("Scheduler started: heart-rate(5s), temperature(30s), location(10s)")
