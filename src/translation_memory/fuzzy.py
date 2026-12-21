from .tokenizer import tokenize, token_set
from .utils import normalize_key, clamp
def levenshtein(a,b):
    if a==b: return 0
    if not a: return len(b)
    if not b: return len(a)
    prev=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        cur=[i]
        for j,cb in enumerate(b,1):
            cur.append(min(prev[j]+1,cur[j-1]+1,prev[j-1]+(ca!=cb)))
        prev=cur
    return prev[-1]
def edit_similarity(a,b):
    a,b=normalize_key(a),normalize_key(b)
    if not a and not b: return 1.0
    return clamp(1-levenshtein(a,b)/max(len(a),len(b),1))
def jaccard(a,b):
    A,B=token_set(a),token_set(b)
    if not A and not B: return 1.0
    if not A or not B: return 0.0
    return len(A&B)/len(A|B)
def dice(a,b):
    A,B=token_set(a),token_set(b)
    if not A and not B: return 1.0
    if not A or not B: return 0.0
    return 2*len(A&B)/(len(A)+len(B))
def fuzzy_score(a,b):
    if normalize_key(a)==normalize_key(b): return 1.0
    return clamp(0.45*edit_similarity(a,b)+0.35*dice(a,b)+0.20*jaccard(a,b))
def band(score):
    if score>=0.99: return "exact"
    if score>=0.85: return "high"
    if score>=0.70: return "medium"
    if score>=0.50: return "low"
    return "none"
