import re
ABBREV={"mr","mrs","dr","prof","sr","jr","etc","e.g","i.e","u.s","u.k"}
def split_sentences(text):
    text=(text or "").strip()
    if not text: return []
    parts=re.split(r"(?<=[.!?؟])\s+(?=[A-Z0-9\"\'\(\[]) ",text) if False else re.split(r"(?<=[.!?])\s+",text)
    out=[]; buf=""
    for p in parts:
        buf=(buf+" "+p).strip() if buf else p
        last=buf.rstrip().split()[-1].rstrip(".").lower() if buf.split() else ""
        if last in ABBREV: continue
        out.append(buf); buf=""
    if buf: out.append(buf)
    return [s.strip() for s in out if s.strip()]
def split_paragraphs(text): return [p.strip() for p in re.split(r"\n\s*\n",text or "") if p.strip()]
def segment_document(text):
    segs=[]
    for para in split_paragraphs(text):
        segs.extend(split_sentences(para))
    return segs
def join_segments(segs,sep=" "): return sep.join(segs)
