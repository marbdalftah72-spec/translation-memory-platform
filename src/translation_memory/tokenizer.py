import re
from .utils import normalize_key
STOP={"the","a","an","and","or","of","to","in","is","el","la","los","las","de","y","en"}
def tokenize(text): return re.findall(r"\w+",normalize_key(text),flags=re.UNICODE)
def content_tokens(text): return [t for t in tokenize(text) if t not in STOP]
def token_set(text): return set(tokenize(text))
def ngrams(tokens,n=2): return [tuple(tokens[i:i+n]) for i in range(max(0,len(tokens)-n+1))]
def char_ngrams(text,n=3):
    s=normalize_key(text); return [s[i:i+n] for i in range(max(0,len(s)-n+1))]
