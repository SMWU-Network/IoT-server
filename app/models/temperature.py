from pydantic import BaseModel
from datetime import datetime

class TemperatureModel(BaseModel):
    deviceId: str
    temperature: float
    timestamp: datetime

    class Config:
        json_encoders = {
            datetime: lambda v: v.strftime("%Y-%m-%d %H:%M:%S")
        }
