def validate(response, sources, confidence, requires_sources=True):
    checks = {
        "non_empty": bool(response.strip()),
        "sources_available": bool(sources) if requires_sources else True,
        "no_placeholder": "TODO" not in response.upper(),
        "confidence_in_range": 0 <= confidence <= 1,
    }

    return {
        "passed": all(checks.values()),
        "checks": checks,
    }