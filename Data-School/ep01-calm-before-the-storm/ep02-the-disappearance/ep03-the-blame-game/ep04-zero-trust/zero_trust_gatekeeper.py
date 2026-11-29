GREEN = "\033[92m"
RED = "\033[91m"
CYAN = "\033[96m"
RESET = "\033[0m"


def evaluate_zero_trust_policy(request_context):
  """Simulates an Open Policy Agent (OPA) Rego policy check."""
  reasons = []

  if not request_context.get("mfa_verified"):
    reasons.append("Missing live MFA cryptographic challenge")
  if not request_context.get("managed_device"):
    reasons.append("Request coming from unmanaged/unknown device")
  if request_context.get("token_age_minutes", 999) > 15:
    reasons.append("Session token expired (> 15 mins old)")

  return len(reasons) == 0, reasons


def run_zero_trust_demo():
  print(f"{CYAN}=== EPISODE 4: ZERO TRUST (NO FREE PASSES) ==={RESET}")

  suspicious_request = {
      "user": "teacher_admin_legacy",
      "role": "VIP_ADMIN",
      "mfa_verified": False,
      "managed_device": False,
      "token_age_minutes": 4320,  # 3-day-old stolen token
  }

  print(f"Inspecting Incoming Cloud Access Request: {suspicious_request}\n")
  allowed, denials = evaluate_zero_trust_policy(suspicious_request)

  if not allowed:
    print(f"{RED}🛡️ ZERO TRUST ACCESS DENIED (OPA Policy Enforced):{RESET}")
    for reason in denials:
      print(f"   - {reason}")
    print(
        f"\n{CYAN}[DATA SQUAD RULE]:{RESET} Never trust a legacy password."
        " Always verify identity, device, and context!"
    )
  else:
    print(f"{GREEN}✅ Access Granted.{RESET}")


if __name__ == "__main__":
  run_zero_trust_demo()
