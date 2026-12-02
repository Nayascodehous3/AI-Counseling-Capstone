
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
AGENTS_FOLDER = PROJECT_ROOT / "COSC490_Project5" / "agents"


def load_agent_class(filename, class_name):
    """Load a teammate's Python class from a file without a .py extension."""
    file_path = AGENTS_FOLDER / filename

    if not file_path.is_file():
        raise FileNotFoundError(f"Agent file not found: {file_path}")

    namespace = {
        "__name__": f"integration_{class_name}",
        "__file__": str(file_path),
    }

    source = file_path.read_text(encoding="utf-8")
    exec(compile(source, str(file_path), "exec"), namespace)

    return namespace[class_name]


SafetyAgent = load_agent_class("safety agent", "SafetyAgent")
ReferralAgent = load_agent_class("refferal agent", "ReferralAgent")


def evaluate_and_refer(message: str) -> dict:
    """Evaluate risk and retrieve the corresponding referral contacts."""
    safety_agent = SafetyAgent()
    referral_agent = ReferralAgent()

    safety_result = safety_agent.evaluate_risk(message)
    risk_level = safety_result["risk_level"]

    referral_result = referral_agent.get_referrals(risk_level)

    return {
        "safety": safety_result,
        "referrals": referral_result,
    }
