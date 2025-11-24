from datetime import datetime
from app.config import SPRING_SERVER_URL, DEVICE_ID
from app.services.sender import send_to_spring
from app.models.event import EventModel

def send_event(event_type: str):
    data = EventModel(
        deviceId=DEVICE_ID,
        event=event_type,
        timestamp=datetime.now()
    ).model_dump(mode="json")

    endpoint = f"{SPRING_SERVER_URL}/event"
    send_to_spring(endpoint, data)
