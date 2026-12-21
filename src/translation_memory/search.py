from .fuzzy import fuzzy_score, band
from .models import Match
from .tokenizer import tokenize
def fuzzy_search(store,query,sl="en",tl="es",threshold=0.5,limit=10):
    scored=[]
    for s in store.all(sl,tl):
        sc=fuzzy_score(query,s.source)
        if sc>=threshold: scored.append(Match(s,sc,"exact" if sc>=0.99 else band(sc)))
    scored.sort(key=lambda m:-m.score)
    return scored[:limit]
def concordance(store,term,sl=None,tl=None,limit=20):
    term=term.lower(); out=[]
    for s in store.all(sl,tl):
        if term in s.source.lower() or term in s.target.lower(): out.append(s)
    return out[:limit]
def keyword_index(store):
    idx={}
    for s in store.all():
        for tok in set(tokenize(s.source)):
            idx.setdefault(tok,[]).append(s.id)
    return idx
