"""
Rideau Canal Skateway - IoT Sensor Simulator
Simulates three sensor stations: Dow's Lake, Fifth Avenue, NAC
Sends data to Azure IoT Hub every 10 seconds
"""

import json
import time
import random
import threading
import os
from datetime import datetime, timezone
from azure.iot.device import IoTHubDeviceClient, Message
from dotenv import load_dotenv

load_dotenv()

# ── Connection strings from .env ──────────────────────────────────────────────
DEVICE_CONNECTION_STRINGS = {
    "Dow's Lake":     os.getenv("DOWS_LAKE_CONNECTION_STRING"),
    "Fifth Avenue":   os.getenv("FIFTH_AVENUE_CONNECTION_STRING"),
    "NAC":            os.getenv("NAC_CONNECTION_STRING"),
}

# ── Realistic baseline values per location ────────────────────────────────────
LOCATION_BASELINES = {
    "Dow's Lake":   {"ice": 32, "surface_temp": -4, "snow": 3, "ext_temp": -8},
    "Fifth Avenue": {"ice": 28, "surface_temp": -3, "snow": 5, "ext_temp": -7},
    "NAC":          {"ice": 35, "surface_temp": -5, "snow": 2, "ext_temp": -9},
}


def generate_reading(location: str) -> dict:
    """Generate a realistic sensor reading with small random variance."""
    base = LOCATION_BASELINES[location]
    return {
        "location":            location,
        "timestamp":           datetime.now(timezone.utc).isoformat(),
        "iceThickness":        round(base["ice"]          + random.uniform(-3,  3),  1),
        "surfaceTemperature":  round(base["surface_temp"] + random.uniform(-2,  2),  1),
        "snowAccumulation":    round(max(0, base["snow"]  + random.uniform(-1,  2)), 1),
        "externalTemperature": round(base["ext_temp"]     + random.uniform(-3,  3),  1),
    }


def simulate_device(location: str, connection_string: str):
    """Connect one device and continuously send sensor data."""
    if not connection_string:
        print(f"[ERROR] No connection string found for '{location}'. Check your .env file.")
        return

    print(f"[{location}] Connecting to IoT Hub...")
    client = IoTHubDeviceClient.create_from_connection_string(connection_string)

    try:
        client.connect()
        print(f"[{location}] Connected. Sending data every 10 seconds...")

        while True:
            reading = generate_reading(location)
            message  = Message(json.dumps(reading))
            message.content_encoding = "utf-8"
            message.content_type     = "application/json"

            client.send_message(message)
            print(f"[{location}] Sent → ice={reading['iceThickness']}cm  "
                  f"surface={reading['surfaceTemperature']}°C  "
                  f"snow={reading['snowAccumulation']}cm  "
                  f"ext={reading['externalTemperature']}°C")

            time.sleep(10)

    except KeyboardInterrupt:
        print(f"[{location}] Stopping...")
    finally:
        client.disconnect()
        print(f"[{location}] Disconnected.")


def main():
    print("=" * 60)
    print("  Rideau Canal Skateway — Sensor Simulator")
    print("  Locations: Dow's Lake | Fifth Avenue | NAC")
    print("=" * 60)

    threads = []
    for location, conn_str in DEVICE_CONNECTION_STRINGS.items():
        t = threading.Thread(
            target=simulate_device,
            args=(location, conn_str),
            daemon=True,
            name=location,
        )
        threads.append(t)
        t.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down all simulators...")


if __name__ == "__main__":
    main()