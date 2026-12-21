import re
from .models import GlossaryTerm
class Glossary:
    def __init__(self): self.terms=[]
    def add(self,source,target,sl="en",tl="es",forbidden=None,note=""):
        t=GlossaryTerm(source,target,sl,tl,forbidden or [],note); self.terms.append(t); return t
    def remove(self,source):
        n=len(self.terms); self.terms=[t for t in self.terms if t.source.lower()!=source.lower()]; return n-len(self.terms)
    def find(self,text,sl=None,tl=None):
        out=[]
        for t in self.terms:
            if sl and t.source_lang!=sl: continue
            if tl and t.target_lang!=tl: continue
            if re.search(r"\b"+re.escape(t.source)+r"\b",text or "",flags=re.I): out.append(t)
        return out
    def check(self,source,target,sl="en",tl="es"):
        issues=[]
        for t in self.find(source,sl,tl):
            if not re.search(re.escape(t.target),target or "",flags=re.I):
                issues.append({"code":"GLOSSARY_MISSING","term":t.source,"expected":t.target})
            for f in t.forbidden:
                if re.search(r"\b"+re.escape(f)+r"\b",target or "",flags=re.I):
                    issues.append({"code":"GLOSSARY_FORBIDDEN","term":t.source,"found":f})
        return issues
    def apply_suggestions(self,source,sl="en",tl="es"):
        return [{"source":t.source,"target":t.target} for t in self.find(source,sl,tl)]
    def __len__(self): return len(self.terms)
    def to_list(self): return [t.to_dict() for t in self.terms]
    def load_list(self,items):
        for d in items: self.terms.append(GlossaryTerm.from_dict(d))
