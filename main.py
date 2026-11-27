# Intelligent IT Ticket Automation System
# Project 3 - IT Support Portfolio

from classifier import classify_ticket
from priority import determine_priority, determine_escalation
from recommendations import get_recommendations


def main():
    print("=" * 50)
    print("INTELLIGENT IT TICKET AUTOMATION SYSTEM")
    print("=" * 50)

    description = input("Describe your IT issue: ").strip()

    if not description:
        print("Please enter a valid issue description.")
        return

    category = classify_ticket(description)
    priority = determine_priority(description, category)
    escalation = determine_escalation(priority)
    recommendations = get_recommendations(category)

    print("\n--- Ticket Analysis ---")
    print("Issue:", description)
    print("Category:", category)
    print("Priority:", priority)
    print("Escalation:", escalation)
    print("Status: Pending review")

    print("\n--- Recommended Troubleshooting ---")

    for number, step in enumerate(recommendations, 1):
        print(f"{number}. {step}")

    print("=" * 50)


if __name__ == "__main__":
    main()
