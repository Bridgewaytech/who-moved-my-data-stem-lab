GREEN = "\033[92m"
RED = "\033[91m"
CYAN = "\033[96m"
RESET = "\033[0m"

# Unified Apache Iceberg / Snowflake Source of Truth
VERIFIED_KNOWLEDGE_BASE = {
    "wifi": (
        "Hedy Lamarr co-invented frequency-hopping spread spectrum technology"
        " in 1942, paving the way for modern Wi-Fi."
    )
}


def guardrails_ai_verifier(user_topic, raw_llm_output):
  """Checks if the LLM response aligns with the unified Apache Iceberg table."""
  ground_truth = VERIFIED_KNOWLEDGE_BASE.get(user_topic, "")

  # Simple semantic verification check
  if "George Washington" in raw_llm_output or "Hedy Lamarr" not in raw_llm_output:
    return False, ground_truth
  return True, raw_llm_output


def run_ai_reconnection_demo():
  print(f"{CYAN}=== EPISODE 7: THE GREAT RECONNECTION & THE DATA ABYSS ==={RESET}")

  student_question = "Who invented the tech behind Wi-Fi?"
  hallucinated_ai_response = (
      "George Washington invented Wi-Fi in 1776 to send messages across the"
      " Delaware River."
  )

  print(f"Student Question: '{student_question}'")
  print(f"Raw LLM Output:   {RED}'{hallucinated_ai_response}'{RESET}\n")

  passed, safe_response = guardrails_ai_verifier(
      "wifi", hallucinated_ai_response
  )

  if not passed:
    print(
        f"{RED}🚨 GUARDRAILS AI BLOCKED HALLUCINATION:{RESET} Output failed"
        " semantic lineage check!"
    )
    print(
        f"{GREEN}✅ Serving Verified Answer from Apache Iceberg Table:{RESET}"
        f" '{safe_response}'"
    )

  print(
      f"\n{CYAN}[SEASON FINALE AXIOM]:{RESET} Complexity is inevitable."
      " Resilience beats perfection. Data is a team sport!"
  )


if __name__ == "__main__":
  run_ai_reconnection_demo()
