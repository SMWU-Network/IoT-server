from pydantic import BaseModel
from datetime import datetime

class LocationModel(BaseModel):
    deviceId: str
    location: str
    timestamp: datetime

    class Config:
        json_encoders = {
            datetime: lambda v: v.strftime("%Y-%m-%dT%H:%M:%S")
        }
