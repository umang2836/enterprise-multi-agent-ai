from dataclasses import dataclass


@dataclass
class Route:
    agent: str
    intent: str
    confidence: float


RULES = {
    "finance": (
        "FinanceAgent",
        "finance_workflow",
        {
            "invoice": 2,
            "payment": 2,
            "vendor": 2,
            "purchase order": 2,
            "tax": 2,
            "expense": 2,
            "refund": 1,
            "billing": 2,
            "financial": 3,
            "finance": 3,
            "financial impact": 3,
            "cost": 2,
            "revenue": 2,
            "transaction": 2,
            "amount": 1,
        },
    ),
    "support": (
        "SupportAgent",
        "customer_support",
        {
            "customer": 1,
            "complaint": 2,
            "ticket": 2,
            "support": 2,
            "refund": 1,
            "issue": 2,
            "problem": 2,
            "subscription": 2,
            "login": 2,
            "password": 2,
            "technical": 2,
        },
    ),
    "compliance": (
        "ComplianceAgent",
        "compliance_review",
        {
            "compliance": 3,
            "regulation": 3,
            "audit": 3,
            "gdpr": 3,
            "privacy": 3,
            "sensitive": 2,
            "approval": 2,
            "risk": 2,
            "legal": 3,
            "regulatory": 3,
            "data protection": 3,
        },
    ),
}


def route(text):
    t = text.lower()

    scores = {}

    for category, (_, _, keywords) in RULES.items():
        score = 0

        for term, weight in keywords.items():
            if term in t:
                score += weight

        scores[category] = score

    best = max(scores, key=scores.get)

    if scores[best] == 0:
        return Route(
            "GeneralAgent",
            "general_query",
            0.55
        )

    sorted_scores = sorted(
        scores.values(),
        reverse=True
    )

    best_score = sorted_scores[0]
    second_score = sorted_scores[1] if len(sorted_scores) > 1 else 0

    # Confidence based on both score and separation
    if best_score > second_score:
        confidence = 0.65 + (
            (best_score - second_score) / max(best_score, 1)
        ) * 0.25
    else:
        confidence = 0.60

    confidence = min(0.95, confidence)

    agent, intent, _ = RULES[best]

    return Route(
        agent,
        intent,
        round(confidence, 3)
    )