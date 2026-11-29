import json
import os

GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
CYAN = "\033[96m"
RESET = "\033[0m"


def run_lineage_investigation():
  print(f"{CYAN}=== EPISODE 2: THE DISAPPEARANCE ==={RESET}")
  print(
      "Checking Student Art Showcase Portal... ⚠️  ALERT: 6 of 12 files"
      " missing from UI!\n"
  )

  # Simulated OpenLineage Event Log
  lineage_trace = [
      {
          "step": 1,
          "job": "student_upload_api",
          "input": "browser_upload",
          "output": "s3://school-art-showcase/staging/",
          "status": "SUCCESS",
      },
      {
          "step": 2,
          "job": "image_resizer_v2",
          "input": "s3://school-art-showcase/staging/",
          "output": "s3://school-art-showcase/quarantine-untagged/",
          "status": "REROUTED",
      },
      {
          "step": 3,
          "job": "showcase_gallery_sync",
          "input": "s3://school-art-showcase/public/",
          "output": "web_frontend",
          "status": "PARTIAL_EMPTY",
      },
  ]

  print(f"{YELLOW}🔍 Running OpenLineage DAG Trace (No Server Reboot)...{RESET}")
  for event in lineage_trace:
    color = RED if event["status"] == "REROUTED" else GREEN
    print(
        f"  Step {event['step']} [{event['job']}]: {event['input']} "
        f"--> {color}{event['output']} ({event['status']}){RESET}"
    )

  print(
      f"\n{CYAN}[ROOT CAUSE FOUND]:{RESET} Files were NOT deleted! Update"
      " script 'image_resizer_v2' routed untagged PNGs to"
      " 'quarantine-untagged/'."
  )
  print(
      f"{GREEN}✅ Restoring routing path and syncing 100% of student"
      f" portfolios.{RESET}"
  )


if __name__ == "__main__":
  run_lineage_investigation()
