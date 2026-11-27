# Automated IT Ticket System Tests

import unittest
from classifier import classify_ticket
from priority import determine_priority, determine_escalation
from recommendations import get_recommendations


class TestTicketSystem(unittest.TestCase):

    def test_network_ticket(self):
        self.assertEqual(
            classify_ticket("VPN not connecting"),
            "Network Support"
        )

    def test_password_ticket(self):
        self.assertEqual(
            classify_ticket("Password reset required"),
            "Identity and Access Management"
        )

    def test_email_ticket(self):
        self.assertEqual(
            classify_ticket("Outlook not working"),
            "Email Support"
        )

    def test_security_ticket(self):
        self.assertEqual(
            classify_ticket("Suspicious phishing email"),
            "Security Incident"
        )

    def test_critical_priority(self):
        self.assertEqual(
            determine_priority(
                "Company-wide server down",
                "Network Support"
            ),
            "P1 - Critical"
        )

    def test_high_priority(self):
        self.assertEqual(
            determine_priority(
                "Employee cannot work",
                "Network Support"
            ),
            "P2 - High"
        )

    def test_escalation(self):
        self.assertEqual(
            determine_escalation("P1 - Critical"),
            "Immediate escalation to incident manager"
        )

    def test_recommendations(self):
        self.assertIn(
            "Check internet connection",
            get_recommendations("Network Support")
        )

    def test_ransomware_ticket(self):
        self.assertEqual(
            classify_ticket(
                "Company-wide ransomware attack affecting all users."
            ),
            "Security Incident"
        )

