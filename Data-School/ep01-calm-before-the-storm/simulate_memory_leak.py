import random
import time

GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
CYAN = "\033[96m"
RESET = "\033[0m"


def run_monitoring_demo():
  print(f"{CYAN}=== EPISODE 1: THE CALM BEFORE THE STORM ==={RESET}")
  print(
      "Monitoring Esports Leaderboard Service (Prometheus Exporter Active)...\n"
  )

  memory_usage_mb = 420
  threshold_mb = 850

  for tick in range(1, 13):
    # Memory quietly creeps up every tick while HTTP status remains 200 OK
    memory_usage_mb += random.randint(45, 70)
    http_status = "200 OK (ALL GREEN)"

    if memory_usage_mb < threshold_mb:
      print(
          f"[Tick {tick:02d}] Public Status: {GREEN}{http_status}{RESET} | "
          f"Hidden RAM Usage: {YELLOW}{memory_usage_mb} MB{RESET}"
      )
    else:
      print(
          f"[Tick {tick:02d}] Public Status: {GREEN}{http_status}{RESET} | "
          f"Hidden RAM Usage: {RED}{memory_usage_mb} MB -> 🚨 PROMETHEUS ANOMALY"
          f" ALERT TRIGGERED!{RESET}"
      )
      print(
          f"\n{CYAN}[DATA SQUAD FIX]:{RESET} Predictive alert caught memory"
          " creep BEFORE the finals froze!"
      )
      break

    time.sleep(0.5)


if __name__ == "__main__":
  run_monitoring_demo()
