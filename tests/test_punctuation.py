import subprocess, sys, tempfile, unittest, unicodedata
from pathlib import Path
from scripts.check_punctuation import check
ROOT=Path(__file__).resolve().parents[1]
class Punctuation(unittest.TestCase):
    def codes(self,s,protect=()): return {v.code for v in check(s,protect)}
    def test_hyphens(self): self.assertEqual(self.codes('Python-এ UIU-র দু-একবার।'),set())
    def test_three_dashes(self):
        for d in '\u2013\u2014\u2015':
            with self.subTest(d=d): self.assertEqual(self.codes('কাজ'+d+'শেষ।'),{'dash'})
    def test_other_dash_not_banned(self): self.assertEqual(self.codes('মা\u2010মেয়ে। ৫−২।'),set())
    def test_ranges(self): self.assertEqual(self.codes(unicodedata.normalize('NFC','সময় ১০–১২, 2020–2022, ৩ – ৫, 2.5–3.0।')),set())
    def test_mixed_range_not_one_number(self): self.assertEqual(self.codes('10–১২।'),set())
    def test_nfc(self):
        self.assertIn('non_nfc',self.codes('Cafe\u0301।')); self.assertNotIn('non_nfc',self.codes('Café।'))
    def test_bengali_canonical(self):
        x='বাড়ি'; self.assertEqual(self.codes(unicodedata.normalize('NFC',x)),set())
    def test_zero_width(self): self.assertEqual(self.codes('ক\u200bথা\ufeff।'),{'zero_width_space','bom'})
    def test_joiners(self): self.assertEqual(self.codes('ক্\u200dষ ক্\u200cষ।'),set())
    def test_mixed_digits(self):
        for x in ('১২3','1,২৩৪','১.5','১২\u200b3'):
            with self.subTest(x=x): self.assertIn('mixed_digits',self.codes(x))
    def test_separate_numbers(self): self.assertEqual(self.codes('১২ টাকা, 50 পয়সা।'),set())
    def test_fake_danda(self):
        for x in ('আমি যাব |','আমি যাব I','আমি যাব|','আমি যাবI','আমি যাব I সে যাবে।'):
            with self.subTest(x=x): self.assertIn('suspect_danda',self.codes(x))
    def test_latin_i_pipe_table(self): self.assertEqual(self.codes('I use Python.\n| নাম | মান |\n| --- | --- |\n| ক | খ |'),set())
    def test_fake_danda_mid(self): self.assertIn('suspect_danda',self.codes('আমি যাব|সে আসবে।'))
    def test_spacing(self): self.assertEqual(self.codes('কথা । অন্য , কথা  আছে।'),{'space_before_punctuation','double_space'})
    def test_indentation(self): self.assertEqual(self.codes('    কথা।\n  আরেক কথা।'),set())
    def test_markdown_linebreak(self): self.assertEqual(self.codes('কথা।  \nআরও কথা।'),set())
    def test_literal_protection(self):
        quote='“কথা—কথা  1২\u200b”'; code='x = 1  |  2'; url='https://example.org/a—b';
        self.assertEqual(self.codes(f'{quote} {code} {url}।',(quote,code,url)),set())
    def test_protect_exact_not_global(self): self.assertEqual(self.codes('“কথা—কথা” অন্য—কথা।',('“কথা—কথা”',)),{'dash'})
    def test_missing_protection(self):
        with self.assertRaises(ValueError): check('কথা।',['absent'])
    def test_empty_protection(self):
        with self.assertRaises(ValueError): check('কথা।',[''])
    def test_cli_exit(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/'a.txt'; f.write_text('কথা—কথা।',encoding='utf-8'); cmd=[sys.executable,str(ROOT/'scripts/check_punctuation.py'),str(f)]
            self.assertEqual(subprocess.run(cmd,capture_output=True).returncode,1)
            self.assertEqual(subprocess.run(cmd+['--protect','কথা—কথা'],capture_output=True).returncode,0)
            self.assertEqual(subprocess.run(cmd+['--protect','absent'],capture_output=True).returncode,2)
    def test_location(self):
        a=check('কথা।\nকথা—কথা।')[0]; self.assertEqual((a.line,a.column),(2,4))
    def test_no_mutation(self):
        x='কথা—কথা।'; check(x); self.assertEqual(x,'কথা—কথা।')
if __name__=='__main__': unittest.main()
