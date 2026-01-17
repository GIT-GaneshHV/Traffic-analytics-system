from fastapi import APIRouter
from backend.app.database.mongodb import traffic_collection

router = APIRouter()

@router.get("/")
def root():
    return {"status": "Traffic Analytics API is running"}

@router.get("/traffic/latest")
def get_latest_traffic(limit: int = 5):
    return list(
        traffic_collection.find(
            {},
            {"_id": 0}
        ).sort("timestamp", -1).limit(limit)
    )

@router.get("/traffic/history")
def get_traffic_history(limit: int = 100):
    """
    Returns historical traffic data (latest first)
    """
    return list(
        traffic_collection.find(
            {},
            {"_id": 0}
        ).sort("timestamp", -1).limit(limit)
    )

@router.get("/traffic/segment/{segment_id}")
def get_traffic_by_segment(segment_id: str, limit: int = 50):
    """
    Returns traffic data for a specific road segment
    """
    return list(
        traffic_collection.find(
            {"segment_id": segment_id},
            {"_id": 0}
        ).sort("timestamp", -1).limit(limit)
    )


@router.get("/traffic/graph")
def traffic_graph():
    data = list(
        traffic_collection.find(
            {"source": "TomTom"},
            {"_id": 0, "timestamp": 1, "current_speed": 1}
        ).sort("timestamp", -1).limit(60)
    )

    data.reverse()

    return {
        "window": "recent_records",
        "points": len(data),
        "data": data
    }

