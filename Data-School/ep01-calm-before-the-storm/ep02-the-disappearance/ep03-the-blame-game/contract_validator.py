GREEN = "\033[92m"
RED = "\033[91m"
CYAN = "\033[96m"
RESET = "\033[0m"

# Official Data Contract agreed upon by Robotics & Coding Clubs
EXPECTED_SCHEMA = {
    "sensor_id": str,
    "temp_celsius": float,
    "battery_pct": int,
    "status": str,
}


def validate_data_contract(payload):
  errors = []
  for field, expected_type in EXPECTED_SCHEMA.items():
    if field not in payload:
      errors.append(f"Missing required column: '{field}'")
    elif not isinstance(payload[field], expected_type):
      errors.append(
          f"Type mismatch on '{field}': expected {expected_type.__name__}, "
          f"got {type(payload[field]).__name__}"
      )
  return errors


def run_contract_demo():
  print(f"{CYAN}=== EPISODE 3: THE BLAME GAME ==={RESET}")

  # Incoming payload where Robotics renamed 'temp_celsius' to 'temperature' and sent a string
  incoming_robotics_payload = {
      "sensor_id": "BOT-04",
      "temperature": "78.4F",  # Breaking change!
      "battery_pct": 88,
      "status": "ONLINE",
  }

  print(f"Incoming Payload from Robotics Club: {incoming_robotics_payload}\n")
  violations = validate_data_contract(incoming_robotics_payload)

  if violations:
    print(
        f"{RED}🛑 DATA CONTRACT VIOLATION DETECTED (Blocked at"
        f" Ingestion):{RESET}"
    )
    for v in violations:
      print(f"   - {v}")
    print(
        f"\n{CYAN}[DATA SQUAD FIX]:{RESET} Pipeline rejected bad schema"
        " automatically. Zero dashboard crashes, zero finger-pointing!"
    )
  else:
    print(f"{GREEN}✅ Data Contract Passed!{RESET}")


if __name__ == "__main__":
  run_contract_demo()
