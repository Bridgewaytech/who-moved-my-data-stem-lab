import time

GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
CYAN = "\033[96m"
RESET = "\033[0m"


def execute_db_command(command, environment="PRODUCTION", has_pr_approval=False):
  print(f"Operator Command: `{command}` | Target: {environment}")

  if "DROP TABLE" in command.upper() and not has_pr_approval:
    print(
        f"{RED}🛑 GUARDRAIL INTERCEPTED:{RESET} Destructive commands require a"
        " reviewed GitOps Pull Request!"
    )
    print(
        f"{YELLOW}🔄 Initiating automated OpenTofu / GitOps snapshot"
        f" verification...{RESET}"
    )
    time.sleep(0.8)
    print(
        f"{GREEN}✅ Table 'student_grades' verified intact (0 rows lost).{RESET}"
    )
    return

  print(f"{GREEN}✅ Command executed safely.{RESET}")


def run_human_factor_demo():
  print(f"{CYAN}=== EPISODE 5: THE HUMAN FACTOR (SAFETY-II) ==={RESET}\n")
  execute_db_command(
      "DROP TABLE student_grades;",
      environment="PRODUCTION",
      has_pr_approval=False,
  )
  print(
      f"\n{CYAN}[DATA SQUAD TAKEAWAY]:{RESET} Don't punish humans for"
      " typos—build engineering guardrails that make the safe path the default"
      " path!"
  )


if __name__ == "__main__":
  run_human_factor_demo()
