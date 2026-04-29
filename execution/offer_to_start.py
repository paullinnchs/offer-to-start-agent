import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "sample-offer.json"
OUTPUT_FILE = ROOT / "outputs" / "sample-offer-to-start-plan.md"


def main():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    lines = [
        "# Offer to Start Plan",
        "",
        f"## Candidate: {data['candidate_name']}",
        f"**Role:** {data['role']}",
        f"**Manager:** {data['manager']}",
        f"**Start Date:** {data['start_date']}",
        f"**Location:** {data['location']}",
        "",
        "## Preboarding Checklist",
        "- Send welcome email",
        "- Confirm signed documents",
        "- Ship equipment",
        "- Create accounts / system access",
        "",
        "## Hiring Manager Tasks",
        "- Prepare 30-day success plan",
        "- Schedule intro meetings",
        "- Block day-one onboarding time",
        "",
        "## IT Tasks",
        f"- Prepare equipment: {data['equipment']}",
        "- Create email / Slack / core tools",
        "",
        "## Risk Flags",
        "- Delayed equipment shipping",
        "- Missing system access",
        "- No manager calendar prep"
    ]

    OUTPUT_FILE.parent.mkdir(exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(lines))

    print(f"Plan saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()