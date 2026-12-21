import json, sqlite3, os
from .models import Segment
from .utils import normalize_key
class MemoryStore:
    """In-memory store with optional JSON / SQLite persistence."""
    def __init__(self): self.segments={}; self._index={}
    def add(self,seg):
        # dedupe by hash: update existing
        for s in self.segments.values():
            if s.hash==seg.hash:
                s.target=seg.target; s.quality=seg.quality; return s
        self.segments[seg.id]=seg; self._index.setdefault(normalize_key(seg.source),[]).append(seg.id); return seg
    def get(self,sid): return self.segments.get(sid)
    def remove(self,sid): return self.segments.pop(sid,None) is not None
    def all(self,sl=None,tl=None,domain=None):
        out=list(self.segments.values())
        if sl: out=[s for s in out if s.source_lang==sl]
        if tl: out=[s for s in out if s.target_lang==tl]
        if domain: out=[s for s in out if s.domain==domain]
        return out
    def exact(self,source,sl="en",tl="es"):
        for sid in self._index.get(normalize_key(source),[]):
            s=self.segments.get(sid)
            if s and s.source_lang==sl and s.target_lang==tl: return s
        for s in self.all(sl,tl):
            if normalize_key(s.source)==normalize_key(source): return s
        return None
    def __len__(self): return len(self.segments)
    def save_json(self,path):
        with open(path,"w",encoding="utf-8") as f: json.dump([s.to_dict() for s in self.all()],f,ensure_ascii=False,indent=2)
    def load_json(self,path):
        with open(path,encoding="utf-8") as f: data=json.load(f)
        for d in data: self.add(Segment.from_dict(d))
        return len(data)
    def save_sqlite(self,path):
        con=sqlite3.connect(path); cur=con.cursor()
        cur.execute("DROP TABLE IF EXISTS segments")
        cur.execute("CREATE TABLE segments(id TEXT PRIMARY KEY,source TEXT,target TEXT,sl TEXT,tl TEXT,domain TEXT,quality REAL,usage INTEGER)")
        for s in self.all(): cur.execute("INSERT INTO segments VALUES(?,?,?,?,?,?,?,?)",(s.id,s.source,s.target,s.source_lang,s.target_lang,s.domain,s.quality,s.usage_count))
        con.commit(); con.close()
    def load_sqlite(self,path):
        con=sqlite3.connect(path); cur=con.cursor(); n=0
        for row in cur.execute("SELECT source,target,sl,tl,domain,quality FROM segments"):
            self.add(Segment(row[0],row[1],row[2],row[3],domain=row[4],quality=row[5])); n+=1
        con.close(); return n
