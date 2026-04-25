from django.core.management import BaseCommand
import json
from confluent_kafka import Consumer, KafkaException
from home.models import LocationUpdate


class Command(BaseCommand):
    help = "Consume location updates from Kafka"

    def handle(self, *args, **options):
        consumer = Consumer({
            'bootstrap.servers': 'localhost:9092',
            'group.id': 'location',
            'auto.offset.reset': 'earliest'
        })
        consumer.subscribe(['lat_long_data'])

        while True:
            msg = consumer.poll(timeout=1.0)
            if msg is None:
                continue
            if msg.error():
                if msg.error().code() == KafkaException._PARTITION_EOF:
                    continue
                else:
                    print(msg.error())
                    break
            data = json.loads(msg.value().decode('utf-8'))
            print(data, "consumer")
            LocationUpdate.objects.create(
                latitude=data['latitude'],
                longitude=data['longitude']
            )