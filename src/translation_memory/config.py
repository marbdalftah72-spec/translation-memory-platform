from dataclasses import dataclass
@dataclass
class Config:
    fuzzy_threshold:float=0.5; max_results:int=10; default_source:str="en"; default_target:str="es"
    auto_approve:bool=True; min_quality:float=0.0
    def validate(self):
        assert 0<=self.fuzzy_threshold<=1; assert self.max_results>0; return True
    @classmethod
    def from_dict(cls,d): return cls(**{k:v for k,v in d.items() if k in cls.__dataclass_fields__})
