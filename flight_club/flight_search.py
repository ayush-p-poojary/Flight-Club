from amadeus import Client, ResponseError
from datetime import datetime, timedelta
from flight_data import FlightData


class FlightSearch:

    def __init__(self):
        self.amadeus = Client(
            client_id="Zc7AcXAHZgXNf9S2aKzzezSnVjLRoDl3",
            client_secret="pArMGm5Us9FoXvmA"
        )

    def search_flight(self, origin, destination):

        tomorrow = (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d")
        return_date = (datetime.now() + timedelta(days=14)).strftime("%Y-%m-%d")

        try:
            response = self.amadeus.shopping.flight_offers_search.get(
                originLocationCode=origin,
                destinationLocationCode=destination,
                departureDate=tomorrow,
                returnDate=return_date,
                adults=1,
                currencyCode="INR",
                max=1
            )
        except ResponseError:
            return None

        if len(response.data) == 0:
            return None

        flight = response.data[0]

        price = float(flight["price"]["total"])
        origin_city = flight["itineraries"][0]["segments"][0]["departure"]["iataCode"]
        destination_city = flight["itineraries"][0]["segments"][0]["arrival"]["iataCode"]

        return FlightData(price, origin_city, destination_city)