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
                    "sensor_id": 1,
                    "temperature": round(
                        random.uniform(18, 25),
                        1
                    )
                }
            )

    print("Mittaus lähetetty anturille {sensor[`id`]}")

    time.sleep(10)