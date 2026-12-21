import re
LANG_RE=re.compile(r"^[a-z]{2,3}(-[a-z]{2})?$")
class ValidationError(ValueError): pass
def validate_lang(code):
    if not LANG_RE.match((code or "").lower()): raise ValidationError(f"invalid language code: {code!r}")
    return code.lower()
def validate_segment(source,target,sl="en",tl="es"):
    if not (source or "").strip(): raise ValidationError("source must not be empty")
    if not (target or "").strip(): raise ValidationError("target must not be empty")
    validate_lang(sl); validate_lang(tl)
    if sl.lower()==tl.lower(): raise ValidationError("source and target language must differ")
    if len(source)>5000: raise ValidationError("source too long")
    return True
def validate_quality(q):
    if not 0<=q<=1: raise ValidationError("quality must be in [0,1]")
    return q
def validate_threshold(t):
    if not 0<=t<=1: raise ValidationError("threshold must be in [0,1]")
    return t
