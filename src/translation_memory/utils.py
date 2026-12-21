import re, hashlib, unicodedata
def normalize(text):
    text=unicodedata.normalize("NFC",text or "")
    return re.sub(r"\s+"," ",text.strip())
def normalize_key(text): return normalize(text).lower()
def slugify(text): return re.sub(r"[^a-z0-9]+","-",normalize_key(text)).strip("-") or "segment"
def content_hash(text): return hashlib.sha256(normalize_key(text).encode()).hexdigest()[:16]
def word_count(text): return len(re.findall(r"\w+",text or "",flags=re.UNICODE))
def char_count(text): return len(text or "")
def extract_numbers(text): return re.findall(r"\d+(?:[.,]\d+)?",text or "")
def extract_placeholders(text): return re.findall(r"\{[^}]+\}|%[sd]|<[^>]+>",text or "")
def clamp(v,lo=0.0,hi=1.0): return max(lo,min(hi,v))
def pct(v): return round(clamp(v)*100,2)
