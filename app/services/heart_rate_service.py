import random
from datetime import datetime
from app.config import SPRING_SERVER_URL, DEVICE_ID
from app.services.sender import send_to_spring
from app.models.heart_rate import HeartRateModel


def send_heart_rate():
    # APScheduler에 의해 5초마다 실행됨

    heart_rate_value = random.randint(55, 110)
    data = HeartRateModel(
        deviceId=DEVICE_ID,
        heartRate=heart_rate_value,
        timestamp=datetime.now()
    ).model_dump(mode="json")

    # SpringBoot 엔드포인트
    endpoint = f"{SPRING_SERVER_URL}/heart-rate"
    send_to_spring(endpoint, data)
