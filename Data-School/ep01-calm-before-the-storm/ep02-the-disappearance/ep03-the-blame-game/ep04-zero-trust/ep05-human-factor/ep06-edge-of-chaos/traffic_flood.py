import random
import time

GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
CYAN = "\033[96m"
RESET = "\033[0m"


def run_chaos_demo():
  print(f"{CYAN}=== EPISODE 6: THE EDGE OF CHAOS ==={RESET}")
  print("Simulating 10,000 concurrent student votes...\n")

  circuit_breaker_open = False
  animations_enabled = True
  votes_processed = 0

  for wave in range(1, 7):
    concurrent_users = wave * 2000

    if concurrent_users > 6000 and not circuit_breaker_open:
      circuit_breaker_open = True
      animations_enabled = False
      print(
          f"{YELLOW}⚡ TRAFFIC SPIKE ({concurrent_users} users): Envoy Circuit"
          f" Breaker TRIPPED!{RESET}"
      )
      print(
          f"{YELLOW}   -> Shedding heavy 3D avatar animations to protect core"
          f" voting database...{RESET}"
      )

    votes_processed += concurrent_users
    mode = (
        f"{GREEN}FULL UI{RESET}"
        if animations_enabled
        else f"{CYAN}GRACEFUL DEGRADATION (CORE ONLY){RESET}"
    )
    print(
        f"[Wave {wave}] Load: {concurrent_users:5d} users | Mode: {mode} | "
        f"Votes Saved: {GREEN}{votes_processed:,}{RESET}"
    )
    time.sleep(0.5)

  print(
      f"\n{GREEN}🏆 100% of votes recorded with zero downtime. Resilience beats"
      f" perfection!{RESET}"
  )


if __name__ == "__main__":
  run_chaos_demo()
