import random
import time
import requests

while True:
    requests.post(
        "http://localhost:8000/data",
        json={
            "sensor_id": 1,
            "temperature": round(
                random.uniform(18, 25),
                1
            )
        }
    )

    print("Mittaus lähetetty")

    time.sleep(10)