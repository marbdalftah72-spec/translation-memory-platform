# Translation Memory Platform

A runnable Python-stdlib-only translation memory (TM) platform:
store source/target segment pairs, fuzzy-match new text against memory,
enforce glossaries, run linguistic QA, segment documents, import/export
TMX-like XML, JSON and CSV, search, report leverage/coverage, and persist
to SQLite or JSON. Includes a CLI and an API-like facade.

## Quick start
```bash
cd project42-translation-memory-platform
PYTHONPATH=src python3 -m translation_memory.cli --help
PYTHONPATH=src python3 -m translation_memory.cli demo
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## Example (API)
```python
from translation_memory import TranslationMemoryPlatform
p=TranslationMemoryPlatform()
p.add_segment("Hello world","Hola mundo","en","es")
print(p.translate("Hello world","en","es"))
print(p.fuzzy_search("Hello worlds","en","es"))
print(p.report())
```

## Subsystems
Models, tokenization/normalization, segmentation, fuzzy scoring
(Levenshtein + token Dice + Jaccard), memory store (in-memory + SQLite +
JSON), glossary/terminology enforcement, validation, QA checks
(numbers, punctuation, tags, length, placeholders), importers/exporters
(JSON/CSV/TMX-like XML), search/indexing, reporting/leverage,
configuration, API facade, CLI.

## Docs
See `docs/` (architecture, api, cli, qa-rules, formats).

## Author

Ammar Abdel Fattah (عمار عبد الفتاح) — AI Engineer

## License
MIT - see LICENSE.


## 📸 Project Snapshot

![Translation Memory Platform project cover](https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,50:203a43,100:2c5364&height=160&section=header&text=Translation%20Memory%20Platform&fontSize=38&fontColor=ffffff&animation=fadeIn)

![Translation Memory Platform repository card](https://github-readme-stats.vercel.app/api/pin/?username=marbdalftah72-spec&repo=translation-memory-platform&theme=tokyonight&hide_border=true)

[🌐 Portfolio](https://marbdalftah72-spec.github.io/portfolio/) · [🐙 GitHub Profile](https://github.com/marbdalftah72-spec)
