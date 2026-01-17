import numpy as np
from backend.app.database.mongodb import traffic_collection

WINDOW_SIZE = 10  # number of time steps per LSTM input


def load_tomtom_data():
    """
    Load only TomTom traffic data sorted by time
    """
    data = list(
        traffic_collection.find(
            {"source": "TomTom"},
            {"_id": 0, "current_speed": 1, "free_flow_speed": 1, "confidence": 1}
        ).sort("timestamp", 1)
    )
    return data


def build_sequences(data, window_size=WINDOW_SIZE):
    """
    Convert time-series into sliding windows
    """
    X = []
    y = []

    for i in range(len(data) - window_size):
        window = data[i:i + window_size]

        X.append([
            [
                step["current_speed"],
                step["free_flow_speed"],
                step["confidence"]
            ]
            for step in window
        ])

        # Predict next speed
        y.append(data[i + window_size]["current_speed"])

    return np.array(X), np.array(y)


if __name__ == "__main__":
    data = load_tomtom_data()
    X, y = build_sequences(data)

    print("Samples:", X.shape)
    print("Targets:", y.shape)
