from datetime import datetime
from pymongo import MongoClient

from backend.app.config import (
    MONGO_URI,
    MONGO_DB,
    MONGO_COLLECTION
)
from backend.app.services.tomtom_service import fetch_traffic, reverse_geocode

# ===============================
# CONFIG FOR THIS SEGMENT
# ===============================
LAT = 12.9716
LON = 77.5946
SEGMENT_ID = "BLR_MG_001"

# ===============================
# MongoDB connection
# ===============================
client = MongoClient(MONGO_URI)
db = client[MONGO_DB]
traffic_collection = db[MONGO_COLLECTION]

def ingest():
    traffic = fetch_traffic(LAT, LON)
    location = reverse_geocode(LAT, LON)

    document = {
        "segment_id": SEGMENT_ID,
        "road_name": location["road_name"],
        "city": location["city"],
        "timestamp": datetime.utcnow(),
        "current_speed": traffic["current_speed"],
        "free_flow_speed": traffic["free_flow_speed"],
        "confidence": traffic["confidence"],
        "lat": LAT,
        "lon": LON,
        "source": "TomTom"
    }

    traffic_collection.insert_one(document)
    print("Inserted TomTom traffic:", document)


import time

if __name__ == "__main__":
    while True:
        ingest()
        time.sleep(60)  # wait 60 seconds