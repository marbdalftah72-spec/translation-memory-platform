import json, csv, io
import xml.etree.ElementTree as ET
from .models import Segment
def from_json(text):
    data=json.loads(text)
    if isinstance(data,dict): data=data.get("segments",[])
    return [Segment.from_dict(d) for d in data]
def from_csv(text):
    out=[]
    for row in csv.DictReader(io.StringIO(text)):
        out.append(Segment(row["source"],row["target"],row.get("source_lang") or "en",row.get("target_lang") or "es",domain=row.get("domain") or "general"))
    return out
def from_tmx(text):
    root=ET.fromstring(text); out=[]
    for tu in root.iter("tu"):
        variants=[]
        for tuv in tu.findall("tuv"):
            lang=tuv.get("{http://www.w3.org/XML/1998/namespace}lang") or tuv.get("xml:lang") or "en"
            seg=tuv.find("seg"); variants.append((lang,(seg.text or "") if seg is not None else ""))
        if len(variants)>=2: out.append(Segment(variants[0][1],variants[1][1],variants[0][0],variants[1][0]))
    return out
def import_file(path):
    text=open(path,encoding="utf-8").read()
    if path.endswith(".json"): return from_json(text)
    if path.endswith(".csv"): return from_csv(text)
    if path.endswith((".tmx",".xml")): return from_tmx(text)
    raise ValueError(f"unsupported format: {path}")
