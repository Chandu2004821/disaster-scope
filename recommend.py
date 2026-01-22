from search import search

def recommend(query):
    results = search(query)
    score = 0
    evidence = []

    for r in results:
        evidence.append(r.payload["content"])
        if r.payload["severity"] in ["high", "critical"]:
            score += 1

    decision = "IMMEDIATE RESCUE REQUIRED" if score >= 2 else "MONITOR SITUATION"
    return decision, evidence

if __name__ == "__main__":
    decision, evidence = recommend("areas with trapped people and flooding")
    print("\nDECISION:", decision)
    print("\nEVIDENCE:")
    for e in evidence:
        print("-", e)
