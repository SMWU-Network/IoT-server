from fastapi import APIRouter
from app.services.event_service import send_event

router = APIRouter(prefix="/event", tags=["Event"])

@router.post("/{event_type}")
def trigger_event(event_type: str):
    event_type = event_type.upper()

    if event_type not in ["FALL", "RISK"]:
        return {"error": "Invalid event type"}

    send_event(event_type)
    return {"message": f"{event_type} event sent to Spring Boot"}
