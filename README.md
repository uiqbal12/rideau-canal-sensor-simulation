# Rideau Canal Sensor Simulation

Simulates IoT sensors at three Rideau Canal Skateway locations, sending real-time JSON data to Azure IoT Hub every 10 seconds.

## Locations
- **Dow's Lake** — baseline ice 32 cm
- **Fifth Avenue** — baseline ice 28 cm
- **NAC** — baseline ice 35 cm

## Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure environment variables
```bash
cp .env.example .env
```
Then open `.env` and paste the three device connection strings from Azure IoT Hub.

### 3. Run the simulator
```bash
python sensor_simulator.py
```

You should see output like:
```
[Dow's Lake] Connected. Sending data every 10 seconds...
[Dow's Lake] Sent → ice=31.4cm  surface=-3.8°C  snow=3.2cm  ext=-7.6°C
```

## Data Format (JSON sent to IoT Hub)
```json
{
  "location": "Dow's Lake",
  "timestamp": "2025-01-15T14:32:00.123456+00:00",
  "iceThickness": 31.4,
  "surfaceTemperature": -3.8,
  "snowAccumulation": 3.2,
  "externalTemperature": -7.6
}
```

## Stopping
Press `Ctrl+C` to stop all simulators gracefully.