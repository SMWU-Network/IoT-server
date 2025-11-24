import random
from datetime import datetime
from app.config import SPRING_SERVER_URL, DEVICE_ID
from app.services.sender import send_to_spring
from app.models.temperature import TemperatureModel


def send_temperature():
    # APScheduler에 의해 30초마다 실행됨

    # 랜덤 체온 생성 (36.3 ~ 37.2)
    temperature_value = round(random.uniform(36.3, 37.2), 1)

    data = TemperatureModel(
        deviceId=DEVICE_ID,
        temperature=temperature_value,
        timestamp=datetime.now()
    ).model_dump(mode="json")

    # SpringBoot 체온 수신 엔드포인트
    endpoint = f"{SPRING_SERVER_URL}/temperature"
    send_to_spring(endpoint, data)
