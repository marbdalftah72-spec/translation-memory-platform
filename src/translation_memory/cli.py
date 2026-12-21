import argparse, json, sys
from .api import TranslationMemoryPlatform
def build_demo(p):
    p.add_many([("Hello world.","Hola mundo."),("Thank you very much.","Muchas gracias."),
                ("The file has 3 pages.","El archivo tiene 3 páginas."),("Good morning.","Buenos días.")])
    p.add_term("file","archivo")
    return p
def main(argv=None):
    ap=argparse.ArgumentParser(prog="tmp-platform",description="Translation Memory Platform")
    sub=ap.add_subparsers(dest="cmd")
    sub.add_parser("demo"); sub.add_parser("report")
    t=sub.add_parser("translate"); t.add_argument("text"); t.add_argument("--source",default="en"); t.add_argument("--target",default="es")
    f=sub.add_parser("fuzzy"); f.add_argument("text")
    q=sub.add_parser("qa"); q.add_argument("source"); q.add_argument("target")
    e=sub.add_parser("export"); e.add_argument("--format",default="json",choices=["json","csv","tmx"])
    a=ap.parse_args(argv)
    p=build_demo(TranslationMemoryPlatform())
    if a.cmd=="translate": print(json.dumps(p.translate(a.text,a.source,a.target),ensure_ascii=False,indent=2))
    elif a.cmd=="fuzzy": print(json.dumps([m.to_dict() for m in p.fuzzy_search(a.text)],ensure_ascii=False,indent=2))
    elif a.cmd=="qa": print(json.dumps(p.qa(a.source,a.target),ensure_ascii=False,indent=2))
    elif a.cmd=="export": print(p.export(a.format))
    elif a.cmd=="report": print(p.report_text())
    else:
        print("Translation Memory Platform demo"); print(p.report_text())
        print(p.translate("Hello world.")); print(p.translate("Hello worlds."))
        print("coverage:",p.coverage(["Hello world.","Unknown sentence here."]))
    return 0
if __name__=="__main__": sys.exit(main())
