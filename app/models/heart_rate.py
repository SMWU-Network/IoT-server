from pydantic import BaseModel
from datetime import datetime

class HeartRateModel(BaseModel):
    deviceId: str
    heartRate: int
    timestamp: datetime

    class Config:
        json_encoders = {
            datetime: lambda v: v.strftime("%Y-%m-%d %H:%M:%S")
        }
