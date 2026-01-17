from pymongo import MongoClient

MONGO_URL = "mongodb://localhost:27017"

client = MongoClient(MONGO_URL)
db = client["traffic_db"]

traffic_collection = db["real_time_traffic"]

