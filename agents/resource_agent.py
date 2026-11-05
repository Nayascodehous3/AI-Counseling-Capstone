
class ResourceAgent:
    """Recommends general educational wellness resources."""

    def __init__(self):
        self.resources = {
            "stress": {
                "title": "Deep Breathing Exercise",
                "description": (
                    "Try breathing in gently for 4 seconds "
                    "and breathing out gently for 6 seconds. "
                    "Repeat at a comfortable pace for one minute."
                )
            },
            "anxiety": {
                "title": "5-4-3-2-1 Grounding Exercise",
                "description": (
                    "Notice 5 things you can see, "
                    "4 things you can feel, "
                    "3 things you can hear, "
                    "2 things you can smell, "
                    "and 1 thing you can taste."
                )
            },
            "sleep": {
                "title": "Healthy Sleep Habits",
                "description": (
                    "Try keeping a consistent bedtime, "
                    "reducing screen use before bed, "
                    "and creating a relaxing nighttime routine."
                )
            },
            "overwhelmed": {
                "title": "Mindfulness Break",
                "description": (
                    "Take a short break and notice your "
                    "surroundings without judging your thoughts."
                )
            },
            "focus": {
                "title": "Structured Study Breaks",
                "description": (
                    "Try focusing on one task for 25 minutes, "
                    "then taking a 5-minute break."
                )
            }
        }

    def recommend_resource(self, concern):
        """Return an educational resource for a concern."""

        concern = concern.strip().lower()

        if concern in self.resources:
            resource = self.resources[concern]

            return {
                "concern": concern,
                "title": resource["title"],
                "description": resource["description"],
                "disclaimer": (
                    "This is general wellness information, "
                    "not professional mental health care."
                )
            }

        return {
            "concern": concern,
            "title": "General Wellness Support",
            "description": (
                "Consider taking a short break, "
                "talking with someone you trust, "
                "or seeking support from a qualified professional."
            ),
            "disclaimer": (
                "This is general wellness information, "
                "not professional mental health care."
            )
        }
