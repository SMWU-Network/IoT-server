from datetime import datetime
from app.config import SPRING_SERVER_URL, DEVICE_ID
from app.services.sender import send_to_spring
from app.models.event import EventModel


def send_risk_event():
    # event_router에서 직접 호출됨

    data = EventModel(
        deviceId=DEVICE_ID,
        event="RISK",
        timestamp=datetime.now()
    ).model_dump(mode="json")

    endpoint = f"{SPRING_SERVER_URL}/event"
    send_to_spring(endpoint, data)

def send_fall_event():
    # event_router에서 직접 호출됨
    
    data = EventModel(
        deviceId=DEVICE_ID,
        event="FALL",
        timestamp=datetime.now()
    ).model_dump(mode="json")

    endpoint = f"{SPRING_SERVER_URL}/event"
    send_to_spring(endpoint, data)
