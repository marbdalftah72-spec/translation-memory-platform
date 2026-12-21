import re
from .models import QAIssue
from .utils import extract_numbers, extract_placeholders
def check_segment(source,target,glossary=None,sl="en",tl="es"):
    issues=[]
    if not target.strip(): issues.append(QAIssue("EMPTY_TARGET","target is empty","error"))
    if source.strip().lower()==target.strip().lower() and len(source)>3:
        issues.append(QAIssue("UNTRANSLATED","target identical to source","warning"))
    if extract_numbers(source)!=extract_numbers(target):
        issues.append(QAIssue("NUMBER_MISMATCH",f"numbers differ {extract_numbers(source)} vs {extract_numbers(target)}","error"))
    if sorted(extract_placeholders(source))!=sorted(extract_placeholders(target)):
        issues.append(QAIssue("PLACEHOLDER_MISMATCH","placeholders/tags differ","error"))
    if source.rstrip()[-1:] in ".!?" and target.rstrip()[-1:] not in ".!?":
        issues.append(QAIssue("PUNCTUATION","final punctuation missing","warning"))
    if len(source)>10:
        ratio=len(target)/max(len(source),1)
        if ratio<0.4 or ratio>2.5: issues.append(QAIssue("LENGTH_RATIO",f"suspicious length ratio {ratio:.2f}","warning"))
    if re.search(r"\s{2,}",target): issues.append(QAIssue("DOUBLE_SPACE","double space in target","info"))
    if target[:1].islower() and source[:1].isupper(): issues.append(QAIssue("CAPITALIZATION","target starts lowercase","info"))
    if glossary:
        for g in glossary.check(source,target,sl,tl):
            issues.append(QAIssue(g["code"],str(g),"error"))
    return issues
def qa_score(issues):
    penalty=sum({"error":0.34,"warning":0.12,"info":0.03}.get(i.severity,0.1) for i in issues)
    return max(0.0,round(1-penalty,4))
def qa_report(pairs,glossary=None):
    all_issues=[]; 
    for s,t in pairs: all_issues.extend(check_segment(s,t,glossary))
    by={}
    for i in all_issues: by[i.code]=by.get(i.code,0)+1
    return {"total":len(all_issues),"by_code":by,"score":qa_score(all_issues),"issues":[i.to_dict() for i in all_issues]}
