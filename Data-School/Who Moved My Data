import json
import os
import random
from datetime import datetime, timedelta

os.makedirs("data", exist_ok=True)


def generate_all():
  print("🚀 Generating synthetic STEM sandbox datasets...")

  # 1. Esports Leaderboard Data (Episode 1)
  teams = [
      "Cyber Falcons",
      "Binary Bears",
      "Quantum Knights",
      "Null Pointers",
      "Cloud Surfers",
  ]
  leaderboard = [
      {
          "match_id": f"M-{100+i}",
          "team": random.choice(teams),
          "score": random.randint(1200, 4500),
          "latency_ms": random.randint(18, 42),
          "timestamp": (
              datetime.now() - timedelta(minutes=30 - i)
          ).isoformat(),
      }
      for i in range(25)
  ]
  with open("data/esports_leaderboard.json", "w") as f:
    json.dump(leaderboard, f, indent=2)

  # 2. Student Art Showcase Manifest (Episode 2)
  art_files = [
      {
          "file_id": f"ART-{200+i}",
          "student": f"Student_{i+1}",
          "title": f"Neon_Horizon_v{i+1}.png",
          "size_mb": round(random.uniform(2.1, 14.8), 2),
          "bucket": "s3://school-art-showcase/public/",
      }
      for i in range(12)
  ]
  with open("data/art_manifest.json", "w") as f:
    json.dump(art_files, f, indent=2)

  # 3. Robotics Sensor Telemetry (Episode 3)
  sensors = [
      {
          "sensor_id": f"BOT-0{i+1}",
          "temp_celsius": round(random.uniform(21.0, 29.5), 1),
          "battery_pct": random.randint(65, 100),
          "status": "ONLINE",
      }
      for i in range(10)
  ]
  with open("data/robotics_sensors.json", "w") as f:
    json.dump(sensors, f, indent=2)

  # 4. Verified History Notes for Study AI (Episode 7)
  study_facts = {
      "wifi_inventor": (
          "Hedy Lamarr co-invented frequency-hopping spread spectrum"
          " technology in 1942, paving the way for modern Wi-Fi and Bluetooth."
      ),
      "first_programmer": (
          "Ada Lovelace wrote the first algorithm intended to be processed by"
          " Charles Babbage's Analytical Engine in 1843."
      ),
      "zero_trust_motto": (
          "Zero Trust security operates on one core principle: Never trust,"
          " always verify."
      ),
  }
  with open("data/verified_study_facts.json", "w") as f:
    json.dump(study_facts, f, indent=2)

  print("✅ All datasets saved inside /data folder!")


if __name__ == "__main__":
  generate_all()
