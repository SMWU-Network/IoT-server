import requests
from datetime import datetime

def send_to_spring(endpoint: str, data: dict):
    # FastAPI에서 Spring Boot로 데이터를 전송하는 공통 함수
    
    try:
        response = requests.post(
            endpoint,
            json=data,
            timeout=3
        )

        # 성공 로그
        print(f"[{datetime.now()}] POST {endpoint} "
                f"status={response.status_code} data={data}")

        return response.status_code

    except requests.exceptions.RequestException as e:
        # 에러 로그
        print(f"[{datetime.now()}] ERROR sending to {endpoint} : {str(e)}")
        return None
