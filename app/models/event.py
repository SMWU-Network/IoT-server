from pydantic import BaseModel
from datetime import datetime

class EventModel(BaseModel):
    deviceId: str
    event: str # RISK, FALL 등 이벤트 유형
    timestamp: datetime

    class Config:
        json_encoders = {
            datetime: lambda v: v.strftime("%Y-%m-%d %H:%M:%S")
        }
