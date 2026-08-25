import requests
import csv
from io import StringIO


def fetch_results(csv_url):
    response = requests.get(csv_url)
    response.raise_for_status()

    decoded = response.content.decode("utf-8")
    reader = csv.reader(StringIO(decoded))

    return list(reader)
