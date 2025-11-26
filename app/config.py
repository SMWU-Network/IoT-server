import os

SPRING_SERVER_URL = "http://localhost:8080/iot"
ID = os.getenv("ID", "5000")
BASE_PREFIX = "senior"

DEVICE_ID = f"{BASE_PREFIX}-{ID}"