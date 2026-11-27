# IT Ticket Classification Engine

def classify_ticket(description):
    ticket = description.lower()

    categories = {
        "Network Support": [
            "vpn", "network", "wifi", "internet"
        ],
        "Identity and Access Management": [
            "password", "login", "locked", "access"
        ],
        "Email Support": [
            "email", "outlook", "mailbox"
        ],
        "Hardware Support": [
            "computer", "laptop", "monitor", "keyboard"
        ],
        "Software Support": [
            "software", "application", "installation"
        ],
        "Security Incident": [
            "phishing", "malware", "virus", "breach"
        ]
    }

    if any(word in ticket for word in categories["Security Incident"]):
        return "Security Incident"

    for category, keywords in categories.items():
        if any(word in ticket for word in keywords):
            return category

    return "General IT Support"
