import json, csv, io
import xml.etree.ElementTree as ET
def to_json(segments): return json.dumps([s.to_dict() for s in segments],ensure_ascii=False,indent=2)
def to_csv(segments):
    buf=io.StringIO(); w=csv.writer(buf); w.writerow(["source","target","source_lang","target_lang","domain","quality"])
    for s in segments: w.writerow([s.source,s.target,s.source_lang,s.target_lang,s.domain,s.quality])
    return buf.getvalue()
def to_tmx(segments,sl="en",tl="es"):
    tmx=ET.Element("tmx",version="1.4"); header=ET.SubElement(tmx,"header",srclang=sl,datatype="PlainText")
    body=ET.SubElement(tmx,"body")
    for s in segments:
        tu=ET.SubElement(body,"tu")
        for lang,text in [(s.source_lang,s.source),(s.target_lang,s.target)]:
            tuv=ET.SubElement(tu,"tuv",{"xml:lang":lang}); seg=ET.SubElement(tuv,"seg"); seg.text=text
    return ET.tostring(tmx,encoding="unicode",xml_declaration=True)
def write_file(path,content):
    with open(path,"w",encoding="utf-8") as f: f.write(content)
    return path
