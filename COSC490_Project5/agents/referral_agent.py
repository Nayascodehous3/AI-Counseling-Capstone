class ReferralAgent:
    def __init__(self):
        self.disclaimer = (
            "Disclaimer: This system is an AI wellness assistant and not a licensed mental health professional, "
            "psychiatrist, or emergency service."
        )

    def get_referrals(self, risk_level: str) -> dict:
        resources = {
            "disclaimer": self.disclaimer,
            "contacts": []
        }
        
        if risk_level == "crisis":
            resources["contacts"] = [
                {"name": "Suicide & Crisis Lifeline", "contact": "Call/Text 988"},
                {"name": "Crisis Text Line", "contact": "Text HOME to 741741"},
                {"name": "Emergency Services", "contact": "911"}
            ]
        elif risk_level == "elevated":
            resources["contacts"] = [
                {"name": "University Counseling Services", "contact": "Contact your campus health center"},
                {"name": "SAMHSA National Helpline", "contact": "1-800-662-4357"}
            ]
            
        return resources
