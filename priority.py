# IT Ticket Priority and Escalation Engine

def determine_priority(description, category):
    ticket = description.lower()

    critical_keywords = [
        "company-wide", "server down",
        "data breach", "ransomware", "all users"
    ]

    high_keywords = [
        "urgent", "cannot work", "system down",
        "locked out", "unable to work"
    ]

    if any(word in ticket for word in critical_keywords):
        return "P1 - Critical"

    elif category == "Security Incident":
        return "P2 - High"

    elif any(word in ticket for word in high_keywords):
        return "P2 - High"

    elif category == "General IT Support":
        return "P4 - Low"

    return "P3 - Medium"


def determine_escalation(priority):
    if priority == "P1 - Critical":
        return "Immediate escalation to incident manager"

    elif priority == "P2 - High":
        return "Escalate to Level 2 Support"

    elif priority == "P3 - Medium":
        return "Assign to Level 1 Support"

    return "Standard support queue"
