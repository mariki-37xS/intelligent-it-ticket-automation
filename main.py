# Intelligent IT Ticket Automation System
# Project 3 - IT Support Portfolio

def main():
    print("=" * 50)
    print("INTELLIGENT IT TICKET AUTOMATION SYSTEM")
    print("=" * 50)

    description = input("Describe your IT issue: ")
    ticket = description.lower()

    if "vpn" in ticket or "network" in ticket:
        category = "Network Support"
    elif "password" in ticket or "login" in ticket:
        category = "Identity and Access Management"
    elif "email" in ticket or "outlook" in ticket:
        category = "Email Support"
    elif "computer" in ticket or "laptop" in ticket:
        category = "Hardware Support"
    else:
        category = "General IT Support"

    print("\n--- Ticket Analysis ---")
    print("Issue:", description)
    print("Category:", category)
    print("Status: Assigned for review")
    print("=" * 50)


if _name_ == "_main_":
    main()
