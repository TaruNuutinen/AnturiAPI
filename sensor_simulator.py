import random
import time
import requests

while True:
    sensors = requests.get(
        "http://localhost:8000/sensor"
    ).json()

    for sensor in sensors:
        if sensor["status"]:

            requests.post(
                "http://localhost:8000/measurement",
                json={
                    "sensor_id": sensor["id"],
                    "temperature": round(
                        random.uniform(18, 25),
                        1
                    )
                }
            )

            print(f"Mittaus lähetetty anturilta {sensor}")

    

    time.sleep(10)