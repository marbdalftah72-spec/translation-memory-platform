from collections import Counter
from .fuzzy import band
def coverage_report(store,queries,sl="en",tl="es",fuzzy_fn=None):
    exact=fuzzy=none=0; words_total=words_covered=0
    for q in queries:
        words_total+=len(q.split())
        m=fuzzy_fn(q,sl,tl) if fuzzy_fn else []
        if m and m[0].score>=0.99: exact+=1; words_covered+=len(q.split())
        elif m: fuzzy+=1; words_covered+=round(len(q.split())*m[0].score)
        else: none+=1
    total=len(queries) or 1
    return {"queries":len(queries),"exact":exact,"fuzzy":fuzzy,"no_match":none,
            "exact_pct":round(exact/total*100,2),"leverage_pct":round(words_covered/max(words_total,1)*100,2),
            "words_total":words_total,"words_covered":words_covered}
def store_stats(store):
    segs=store.all()
    return {"segments":len(segs),"source_words":sum(s.source_words for s in segs),
            "target_words":sum(s.target_words for s in segs),
            "languages":dict(Counter(f"{s.source_lang}->{s.target_lang}" for s in segs)),
            "domains":dict(Counter(s.domain for s in segs)),
            "avg_quality":round(sum(s.quality for s in segs)/len(segs),4) if segs else 0,
            "total_usage":sum(s.usage_count for s in segs)}
def format_report(stats):
    lines=["Translation Memory Report","="*28]
    for k,v in stats.items(): lines.append(f"{k}: {v}")
    return "\n".join(lines)
