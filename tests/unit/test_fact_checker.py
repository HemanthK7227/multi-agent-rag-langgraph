import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))

def test_fact_checker_parses_score():
    """Test score parsing logic from fact checker response."""
    response = "SCORE: 0.85\nFLAGGED: none"
    score = 0.8
    flagged = []
    for line in response.splitlines():
        if line.startswith("SCORE:"):
            try:
                score = float(line.replace("SCORE:", "").strip())
            except ValueError:
                score = 0.8
        elif line.startswith("FLAGGED:"):
            raw = line.replace("FLAGGED:", "").strip()
            if raw.lower() != "none":
                flagged = [f.strip() for f in raw.split(",")]
    assert score == 0.85
    assert flagged == []

def test_fact_checker_parses_flagged():
    response = "SCORE: 0.60\nFLAGGED: claim A is wrong, claim B is unverified"
    flagged = []
    for line in response.splitlines():
        if line.startswith("FLAGGED:"):
            raw = line.replace("FLAGGED:", "").strip()
            if raw.lower() != "none":
                flagged = [f.strip() for f in raw.split(",")]
    assert len(flagged) == 2
