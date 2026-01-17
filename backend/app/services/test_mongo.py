from datetime import datetime
from backend.app.database.mongodb import traffic_collection


doc = {
    "segment_id": "R001",
    "timestamp": datetime.utcnow(),
    "speed": 35,
    "vehicle_count": 20,
    "source": "test"
}

traffic_collection.insert_one(doc)
print("Mongo insert OK")
