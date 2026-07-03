import sys

from data_manager import DataManager
from flight_search import FlightSearch
from notification_manager import NotificationManager

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ORIGIN_CITY_IATA = "DEL"

data_manager = DataManager()
flight_search = FlightSearch()
notification_manager = NotificationManager()

sheet_data = data_manager.get_destination_data()

if not sheet_data:
    print("No destination data available. Please check your network and Sheety API settings.")
else:
    for city in sheet_data:
        destination_code = city["iataCode"]
        lowest_price = city["lowestPrice"]

        flight = flight_search.search_flight(ORIGIN_CITY_IATA, destination_code)

        if flight is None:
            print(f"No flights found for {city['city']}")
            continue

        print(f"{city['city']} -> Rs{flight.price}")

        if flight.price < lowest_price:
            print("Cheap flight found!")

            message = f"""
Low price alert!

From {flight.origin} to {flight.destination}
Price: Rs{flight.price}
"""

            notification_manager.send_email(message)