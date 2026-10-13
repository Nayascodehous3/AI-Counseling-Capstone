
from agents.resource_agent import ResourceAgent

agent = ResourceAgent()

test_concerns = [
    "stress",
    "anxiety",
    "sleep",
    "overwhelmed",
    "focus",
    "unknown"
]

for concern in test_concerns:
    print("\n----------------------------")
    print("User concern:", concern)

    result = agent.recommend_resource(concern)

    print("Recommended:", result["title"])
    print("Description:", result["description"])
    print("Disclaimer:", result["disclaimer"])
