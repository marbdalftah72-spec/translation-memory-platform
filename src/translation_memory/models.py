from dataclasses import dataclass,field,asdict
import time, uuid
from .utils import normalize, content_hash, word_count
@dataclass
class Segment:
    source:str; target:str; source_lang:str="en"; target_lang:str="es"
    domain:str="general"; context:str=""; quality:float=1.0
    id:str=field(default_factory=lambda: uuid.uuid4().hex[:12])
    created_at:float=field(default_factory=time.time)
    usage_count:int=0; approved:bool=True; tags:list=field(default_factory=list)
    def __post_init__(self):
        self.source=normalize(self.source); self.target=normalize(self.target)
        self.source_lang=self.source_lang.lower(); self.target_lang=self.target_lang.lower()
    @property
    def hash(self): return content_hash(f"{self.source_lang}|{self.target_lang}|{self.source}")
    @property
    def source_words(self): return word_count(self.source)
    @property
    def target_words(self): return word_count(self.target)
    def to_dict(self): d=asdict(self); d["hash"]=self.hash; return d
    @classmethod
    def from_dict(cls,d): return cls(**{k:v for k,v in d.items() if k in cls.__dataclass_fields__})
@dataclass
class GlossaryTerm:
    source:str; target:str; source_lang:str="en"; target_lang:str="es"
    forbidden:list=field(default_factory=list); note:str=""; case_sensitive:bool=False
    def to_dict(self): return asdict(self)
    @classmethod
    def from_dict(cls,d): return cls(**{k:v for k,v in d.items() if k in cls.__dataclass_fields__})
@dataclass
class Match:
    segment:Segment; score:float; kind:str="fuzzy"
    def to_dict(self): return {"segment":self.segment.to_dict(),"score":round(self.score,4),"kind":self.kind}
@dataclass
class QAIssue:
    code:str; message:str; severity:str="warning"; segment_id:str=""
    def to_dict(self): return asdict(self)
