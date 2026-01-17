import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
from tensorflow.keras.optimizers import Adam

from backend.app.ml.feature_engineering import load_tomtom_data, build_sequences

# Load data
data = load_tomtom_data()
X, y = build_sequences(data)

# Train / validation split (80/20)
split = int(0.8 * len(X))
X_train, X_val = X[:split], X[split:]
y_train, y_val = y[:split], y[split:]

print("Training samples:", X_train.shape)
print("Validation samples:", X_val.shape)

# Build LSTM model
model = Sequential([
    LSTM(64, input_shape=(X.shape[1], X.shape[2])),
    Dense(1)
])

model.compile(
    optimizer=Adam(learning_rate=0.001),
    loss="mse"
)

# Train model
history = model.fit(
    X_train,
    y_train,
    validation_data=(X_val, y_val),
    epochs=20,
    batch_size=8
)

# Save model
model.save("backend/app/ml/lstm_traffic_model.h5")

print("✅ LSTM model trained and saved")
