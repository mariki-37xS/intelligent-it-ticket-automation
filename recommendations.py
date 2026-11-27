# IT Troubleshooting Recommendation Engine

def get_recommendations(category):
    recommendations = {
        "Network Support": [
            "Check internet connection",
            "Verify VPN configuration",
            "Check network adapter settings",
            "Escalate to network support if unresolved"
        ],

        "Identity and Access Management": [
            "Verify employee identity",
            "Check account lockout status",
            "Follow approved password reset procedures",
            "Verify MFA configuration"
        ],

        "Email Support": [
            "Check email service status",
            "Verify mailbox configuration",
            "Restart the email application"
        ],

        "Hardware Support": [
            "Check power and physical connections",
            "Run hardware diagnostics",
            "Escalate if hardware replacement is required"
        ],

        "Software Support": [
            "Check application error messages",
            "Verify software version",
            "Check for approved updates"
        ],

        "Security Incident": [
            "Report incident to the security team",
            "Preserve relevant evidence",
            "Follow approved incident response procedures"
        ],

        "General IT Support": [
            "Gather additional information",
            "Review knowledge base articles",
            "Assign ticket to support team"
        ]
    }

    return recommendations.get(
        category,
        recommendations["General IT Support"]
    )
