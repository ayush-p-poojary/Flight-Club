import requests
from requests.exceptions import RequestException

SHEETY_ENDPOINT = "https://api.sheety.co/57ec16034af83439586f0887c601328e/copyOfFlightDeals/prices"

class DataManager:

    def __init__(self):
        self.destination_data = []

    def get_destination_data(self):
        try:
            response = requests.get(SHEETY_ENDPOINT, timeout=10)
            response.raise_for_status()
            data = response.json()
            self.destination_data = data.get("prices", [])
        except RequestException as error:
            print(f"Warning: could not load destination data ({error}).")
            self.destination_data = []
        return self.destination_data