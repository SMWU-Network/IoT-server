import os

SPRING_SERVER_URL = "http://localhost:8080/iot"

ID = os.getenv("DEVICE_ID", "5000")
print(f"💡 Using Device ID: {ID}")

BASE_PREFIX = "senior"

DEVICE_ID = f"{BASE_PREFIX}-{ID}"