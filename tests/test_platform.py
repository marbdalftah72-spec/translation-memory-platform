import unittest, os, tempfile, json
from translation_memory import TranslationMemoryPlatform, Segment, Config
from translation_memory.fuzzy import levenshtein, fuzzy_score, jaccard, dice, band, edit_similarity
from translation_memory.tokenizer import tokenize, content_tokens, ngrams
from translation_memory.segmentation import split_sentences, segment_document, split_paragraphs
from translation_memory.utils import normalize, slugify, word_count, extract_numbers, extract_placeholders
from translation_memory.validation import validate_segment, ValidationError, validate_lang
from translation_memory.glossary import Glossary
from translation_memory.qa import check_segment, qa_score
from translation_memory.cli import main
class TestFuzzy(unittest.TestCase):
    def test_lev0(self): self.assertEqual(levenshtein("abc","abc"),0)
    def test_lev1(self): self.assertEqual(levenshtein("abc","abd"),1)
    def test_lev_empty(self): self.assertEqual(levenshtein("","abc"),3)
    def test_exact_score(self): self.assertEqual(fuzzy_score("Hello world","hello  world"),1.0)
    def test_similar_high(self): self.assertGreater(fuzzy_score("Hello world","Hello worlds"),0.6)
    def test_dissimilar_low(self): self.assertLess(fuzzy_score("Hello world","Quantum physics lecture"),0.5)
    def test_jaccard(self): self.assertAlmostEqual(jaccard("a b","b c"),1/3)
    def test_dice(self): self.assertAlmostEqual(dice("a b","b c"),0.5)
    def test_band_exact(self): self.assertEqual(band(1.0),"exact")
    def test_band_none(self): self.assertEqual(band(0.1),"none")
    def test_edit_sim(self): self.assertEqual(edit_similarity("abc","abc"),1.0)
class TestText(unittest.TestCase):
    def test_tokenize(self): self.assertEqual(tokenize("Hello, World!"),["hello","world"])
    def test_content(self): self.assertNotIn("the",content_tokens("the cat"))
    def test_ngrams(self): self.assertEqual(len(ngrams(["a","b","c"])),2)
    def test_sentences(self): self.assertEqual(len(split_sentences("One. Two! Three?")),3)
    def test_segment_doc(self): self.assertEqual(len(segment_document("One. Two.\n\nThree.")),3)
    def test_paragraphs(self): self.assertEqual(len(split_paragraphs("A\n\nB")),2)
    def test_normalize(self): self.assertEqual(normalize("  a   b "),"a b")
    def test_slug(self): self.assertEqual(slugify("Hello World!"),"hello-world")
    def test_words(self): self.assertEqual(word_count("one two three"),3)
    def test_numbers(self): self.assertEqual(extract_numbers("3 pages, 2.5 kg"),["3","2.5"])
    def test_placeholders(self): self.assertIn("{name}",extract_placeholders("Hi {name} <b>"))
class TestValidation(unittest.TestCase):
    def test_ok(self): self.assertTrue(validate_segment("Hi","Hola"))
    def test_empty(self):
        with self.assertRaises(ValidationError): validate_segment("","Hola")
    def test_same_lang(self):
        with self.assertRaises(ValidationError): validate_segment("Hi","Hi","en","en")
    def test_bad_lang(self):
        with self.assertRaises(ValidationError): validate_lang("english!")
    def test_lang_ok(self): self.assertEqual(validate_lang("EN"),"en")
class TestGlossaryQA(unittest.TestCase):
    def test_glossary_missing(self):
        g=Glossary(); g.add("file","archivo")
        self.assertEqual(g.check("Open file","Abrir documento")[0]["code"],"GLOSSARY_MISSING")
    def test_glossary_ok(self):
        g=Glossary(); g.add("file","archivo"); self.assertEqual(g.check("Open file","Abrir archivo"),[])
    def test_forbidden(self):
        g=Glossary(); g.add("file","archivo",forbidden=["fichero"])
        self.assertTrue(any(i["code"]=="GLOSSARY_FORBIDDEN" for i in g.check("file","fichero")))
    def test_qa_number(self): self.assertTrue(any(i.code=="NUMBER_MISMATCH" for i in check_segment("3 pages.","5 páginas.")))
    def test_qa_placeholder(self): self.assertTrue(any(i.code=="PLACEHOLDER_MISMATCH" for i in check_segment("Hi {name}","Hola")))
    def test_qa_clean(self): self.assertEqual(check_segment("Hello world.","Hola mundo."),[])
    def test_qa_score(self): self.assertEqual(qa_score([]),1.0)
    def test_qa_untranslated(self): self.assertTrue(any(i.code=="UNTRANSLATED" for i in check_segment("Hello world","Hello world")))
class TestPlatform(unittest.TestCase):
    def setUp(self):
        self.p=TranslationMemoryPlatform()
        self.p.add_many([("Hello world.","Hola mundo."),("Thank you.","Gracias."),("Good morning.","Buenos días.")])
    def test_len(self): self.assertEqual(len(self.p),3)
    def test_exact(self): self.assertEqual(self.p.translate("Hello world.")["target"],"Hola mundo.")
    def test_exact_kind(self): self.assertEqual(self.p.translate("Hello world.")["kind"],"exact")
    def test_fuzzy(self): self.assertGreater(self.p.translate("Hello worlds.")["score"],0.5)
    def test_no_match(self): self.assertEqual(self.p.translate("Zebra quantum flux capacitor xyz")["kind"],"none")
    def test_dedupe(self):
        self.p.add_segment("Hello world.","Hola mundo!"); self.assertEqual(len(self.p),3)
    def test_concordance(self): self.assertEqual(len(self.p.concordance("hello")),1)
    def test_report(self): self.assertEqual(self.p.report()["segments"],3)
    def test_report_text(self): self.assertIn("segments",self.p.report_text())
    def test_coverage(self):
        c=self.p.coverage(["Hello world.","Nothing matches this at all xyz"]); self.assertEqual(c["exact"],1)
    def test_document(self): self.assertEqual(len(self.p.translate_document("Hello world. Thank you.")),2)
    def test_export_json(self): self.assertEqual(len(json.loads(self.p.export("json"))),3)
    def test_export_csv(self): self.assertIn("source,target",self.p.export("csv"))
    def test_export_tmx(self): self.assertIn("<tmx",self.p.export("tmx"))
    def test_import_json_roundtrip(self):
        q=TranslationMemoryPlatform(); self.assertEqual(q.import_text(self.p.export("json"),"json"),3)
    def test_import_csv_roundtrip(self):
        q=TranslationMemoryPlatform(); self.assertEqual(q.import_text(self.p.export("csv"),"csv"),3)
    def test_import_tmx_roundtrip(self):
        q=TranslationMemoryPlatform(); self.assertEqual(q.import_text(self.p.export("tmx"),"tmx"),3)
    def test_save_load_json(self):
        with tempfile.TemporaryDirectory() as d:
            path=os.path.join(d,"tm.json"); self.p.save(path)
            q=TranslationMemoryPlatform(); q.load(path); self.assertEqual(len(q),3)
    def test_save_load_sqlite(self):
        with tempfile.TemporaryDirectory() as d:
            path=os.path.join(d,"tm.db"); self.p.save(path)
            q=TranslationMemoryPlatform(); q.load(path); self.assertEqual(len(q),3)
    def test_qa_api(self): self.assertEqual(self.p.qa("Hello.","Hola.")["score"],1.0)
    def test_usage(self):
        self.p.translate("Hello world."); self.assertGreaterEqual(self.p.report()["total_usage"],1)
    def test_remove(self):
        seg=self.p.store.all()[0]; self.assertTrue(self.p.store.remove(seg.id))
    def test_segment_dict(self): self.assertIn("hash",Segment("Hi","Hola").to_dict())
    def test_config(self): self.assertTrue(Config().validate())
    def test_cli_demo(self): self.assertEqual(main(["demo"]),0)
    def test_cli_report(self): self.assertEqual(main(["report"]),0)
    def test_cli_translate(self): self.assertEqual(main(["translate","Hello world."]),0)
    def test_cli_export(self): self.assertEqual(main(["export","--format","csv"]),0)
if __name__=="__main__": unittest.main()
