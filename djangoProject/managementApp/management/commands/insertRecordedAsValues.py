from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from ...viewFunctions import getAllSimilarFungi
from ...models import Record
import datetime
import json
import os

ROOT_DIR = os.path.dirname(__file__)

class Command(BaseCommand):
    help = ''

    def handle(self, *args, **options):
        print("inserting recorded as values...")
        
        with open(ROOT_DIR + '/recordedAsValues.json') as json_file:
            values = json.load(json_file)

        index = 0
        for val in values:
            try:
                record = Record.objects.get(uniqueCode = val["uniqueCode"])
            except:
                continue
            record.recordedAs = val["recordedAs"]
            record.save()
            index += 1
            if index % 1000 == 0:
                print(f"{index} / {len(values)}")

        print(f"completed insert")
