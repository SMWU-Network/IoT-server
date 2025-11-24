import random
from datetime import datetime
from app.config import SPRING_SERVER_URL, DEVICE_ID
from app.services.sender import send_to_spring
from app.models.location import LocationModel

LOCATIONS = ["ROOM", "BATHROOM", "LIVING_ROOM", "OUTSIDE"]

def send_location():
    # APScheduler에 의해 10초마다 실행됨

    location_value = random.choice(LOCATIONS)
    data = LocationModel(
        deviceId=DEVICE_ID,
        location=location_value,
        timestamp=datetime.now()
    ).model_dump(mode="json")

    # SpringBoot 수신 엔드포인트
    endpoint = f"{SPRING_SERVER_URL}/location"
    send_to_spring(endpoint, data)
