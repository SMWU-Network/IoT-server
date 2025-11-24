from fastapi import APIRouter
from app.services.event_service import send_risk_event, send_fall_event

router = APIRouter(
    prefix="/event",
    tags=["Event"]
)

@router.post("/fall")
def fall_event():
    send_fall_event()
    return {"message": "Fall event sent to Spring Boot"}

@router.post("/risk")
def risk_event():
    send_risk_event()
    return {"message": "Risk event sent to Spring Boot"}
