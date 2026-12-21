from .store import MemoryStore
from .glossary import Glossary
from .models import Segment
from .validation import validate_segment, validate_threshold
from .search import fuzzy_search, concordance
from .qa import check_segment, qa_report, qa_score
from .segmentation import segment_document
from .reporting import coverage_report, store_stats, format_report
from . import exporters, importers
from .config import Config
class TranslationMemoryPlatform:
    """API-like facade over all subsystems."""
    def __init__(self,config=None):
        self.config=config or Config(); self.config.validate()
        self.store=MemoryStore(); self.glossary=Glossary()
    def add_segment(self,source,target,sl=None,tl=None,domain="general",quality=1.0,tags=None):
        sl=sl or self.config.default_source; tl=tl or self.config.default_target
        validate_segment(source,target,sl,tl)
        return self.store.add(Segment(source,target,sl,tl,domain=domain,quality=quality,tags=tags or []))
    def add_many(self,pairs,sl=None,tl=None,**kw): return [self.add_segment(s,t,sl,tl,**kw) for s,t in pairs]
    def translate(self,text,sl=None,tl=None):
        sl=sl or self.config.default_source; tl=tl or self.config.default_target
        seg=self.store.exact(text,sl,tl)
        if seg: seg.usage_count+=1; return {"target":seg.target,"score":1.0,"kind":"exact","segment_id":seg.id}
        m=self.fuzzy_search(text,sl,tl)
        if m: m[0].segment.usage_count+=1; return {"target":m[0].segment.target,"score":round(m[0].score,4),"kind":m[0].kind,"segment_id":m[0].segment.id}
        return {"target":"","score":0.0,"kind":"none","segment_id":None}
    def translate_document(self,text,sl=None,tl=None):
        return [dict(source=s,**self.translate(s,sl,tl)) for s in segment_document(text)]
    def fuzzy_search(self,query,sl=None,tl=None,threshold=None,limit=None):
        sl=sl or self.config.default_source; tl=tl or self.config.default_target
        t=self.config.fuzzy_threshold if threshold is None else validate_threshold(threshold)
        return fuzzy_search(self.store,query,sl,tl,t,limit or self.config.max_results)
    def concordance(self,term,**kw): return concordance(self.store,term,**kw)
    def add_term(self,*a,**kw): return self.glossary.add(*a,**kw)
    def qa(self,source,target,sl=None,tl=None):
        issues=check_segment(source,target,self.glossary,sl or self.config.default_source,tl or self.config.default_target)
        return {"issues":[i.to_dict() for i in issues],"score":qa_score(issues)}
    def qa_pairs(self,pairs): return qa_report(pairs,self.glossary)
    def coverage(self,queries,sl=None,tl=None):
        return coverage_report(self.store,queries,sl or self.config.default_source,tl or self.config.default_target,
                               fuzzy_fn=lambda q,a,b: self.fuzzy_search(q,a,b))
    def report(self): return store_stats(self.store)
    def report_text(self): return format_report(self.report())
    def export(self,fmt="json"):
        segs=self.store.all()
        return {"json":exporters.to_json,"csv":exporters.to_csv,"tmx":exporters.to_tmx}[fmt](segs)
    def import_text(self,text,fmt="json"):
        fn={"json":importers.from_json,"csv":importers.from_csv,"tmx":importers.from_tmx}[fmt]
        segs=fn(text)
        for s in segs: self.store.add(s)
        return len(segs)
    def save(self,path):
        if path.endswith(".db") or path.endswith(".sqlite"): self.store.save_sqlite(path)
        else: self.store.save_json(path)
        return path
    def load(self,path):
        if path.endswith((".db",".sqlite")): return self.store.load_sqlite(path)
        return self.store.load_json(path)
    def __len__(self): return len(self.store)
