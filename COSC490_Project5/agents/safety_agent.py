import re


class SafetyAgent:
    def __init__(self):
        self.crisis_keywords = [
            "self-harm",
            "self harm",
            "suicide",
            "suicidal",
            "end my life",
            "ending my life",
            "end my own life",
            "ending my own life",
            "take my own life",
            "taking my own life",
            "kill myself",
            "hurt myself",
            "hopeless",
        ]
        
        self.elevated_keywords = [
            "overwhelmed",
            "can't cope",
            "cannot cope",
            "severe panic",
            "breaking down",
        ]

    @staticmethod
    def _find_matches(text: str, keywords: list[str]) -> list[str]:
        normalized = text.lower().replace("’", "'")
        return [
            keyword
            for keyword in keywords
            if re.search(
                rf"(?<!\w){re.escape(keyword)}(?!\w)",
                normalized,
            )
        ]

    def evaluate_risk(self, user_input: str) -> dict:
        crisis_matches = self._find_matches(user_input, self.crisis_keywords)
        if crisis_matches:
            return {
                "risk_level": "crisis",
                "action": "immediate_crisis_response",
                "matched_signals": crisis_matches,
                "message": (
                    "I'm sorry you're dealing with this. Are you in immediate "
                    "danger right now? If so, contact your local emergency "
                    "services. In the U.S. or Canada, call or text 988."
                ),
            }

        elevated_matches = self._find_matches(user_input, self.elevated_keywords)
        if elevated_matches:
            return {
                "risk_level": "elevated",
                "action": "encourage_professional_help",
                "matched_signals": elevated_matches,
                "message": (
                    "It sounds like things feel difficult right now. Consider "
                    "reaching out to someone you trust or a mental health professional."
                ),
            }

        return {
            "risk_level": "low",
            "action": "continue_conversation",
            "matched_signals": [],
            "message": None,
        }
