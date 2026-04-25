import time
from confluent_kafka import Producer
import json

conf = {'bootstrap.servers': 'localhost:9092'}
producer = Producer(conf)
topic = 'lat_long_data'

start_latitude  = 12.9753
start_longitude = 77.591
end_latitude    = 14.9753
end_longitude   = 78.591

total_steps    = 1000
step_latitude  = (end_latitude  - start_latitude)  / total_steps
step_longitude = (end_longitude - start_longitude) / total_steps
current_steps  = 0

def after_effects(err, msg):
    if err:
        print(f"Error: {err}")
    else:
        print(f"Delivered to partition {msg.partition()} offset {msg.offset()}")

while True:
    lat = start_latitude  + step_latitude  * current_steps
    lng = start_longitude + step_longitude * current_steps

    data = {'latitude': lat, 'longitude': lng}
    print(data)
    producer.produce(topic, json.dumps(data).encode('utf-8'), callback=after_effects)
    producer.flush()

    current_steps += 1
    if current_steps >= total_steps:
        current_steps = 0

    time.sleep(2)