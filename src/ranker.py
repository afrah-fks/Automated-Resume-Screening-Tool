def rank_candidates(results):
    return sorted(results, key=lambda x: x['score'], reverse=True)


def shortlist_candidates(results, threshold=0.5):
    shortlisted = [r for r in results if r['score'] >= threshold]
    rejected = [r for r in results if r['score'] < threshold]

    return shortlisted, rejected