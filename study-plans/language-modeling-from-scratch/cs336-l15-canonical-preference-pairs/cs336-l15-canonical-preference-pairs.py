from itertools import combinations

def canonical_preference_pairs(records):
    """
    Returns: dictionary containing stable winner-loser preference pairs
    """
    pairs = []
    for record in records:
        ordered = sorted(record["candidates"], key=lambda candidate: candidate["rank"])
        for winner, loser in combinations(ordered, 2):
            pairs.append({
                "prompt_id": record["prompt_id"],
                "winner_id": winner["id"],
                "loser_id": loser["id"],
            })
    return {"pairs": pairs}
