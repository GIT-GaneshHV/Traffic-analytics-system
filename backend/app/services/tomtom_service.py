import requests
from backend.app.config import TOMTOM_API_KEY

def fetch_traffic(lat, lon):
    url = (
        f"https://api.tomtom.com/traffic/services/4/"
        f"flowSegmentData/absolute/10/json"
        f"?point={lat},{lon}"
        f"&key={TOMTOM_API_KEY}"
    )


    response = requests.get(url)
    response.raise_for_status()

    data = response.json()["flowSegmentData"]

    return {
        "current_speed": data["currentSpeed"],
        "free_flow_speed": data["freeFlowSpeed"],
        "confidence": data.get("confidence", 1.0)
    }


def reverse_geocode(lat, lon):
    url = (
        f"https://api.tomtom.com/search/2/"
        f"reverseGeocode/{lat},{lon}.json"
        f"?key={TOMTOM_API_KEY}"
    )

    response = requests.get(url)
    response.raise_for_status()

    address = response.json()["addresses"][0]["address"]

    return {
        "road_name": address.get("streetName", "Unknown Road"),
        "city": address.get("municipality", "Unknown City")
    }
