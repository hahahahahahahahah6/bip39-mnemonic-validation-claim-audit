import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from bip39_mnemonic_validation_claim_audit.audit import audit, claims, evidence, prose
from bip39_mnemonic_validation_claim_audit.phrases import BIP39MNEMONICVALIDATION as YES, NOBIP39MNEMONICVALIDATION as NO, GENERIC_NAMES, README_PROSE_BAN


class AuditTests(unittest.TestCase):
    def test_lists(self):
        self.assertEqual((len(set(YES)), len(set(NO)), len(set(GENERIC_NAMES))), (50, 24, 24))
        self.assertEqual(set(README_PROSE_BAN), set(YES + NO))
        self.assertTrue(all(any(y in n for y in YES) for n in NO))
        self.assertTrue(all(n.replace('_', ' ') in YES for n in GENERIC_NAMES))

    def test_claims(self):
        for phrase in YES:
            with self.subTest(phrase=phrase): self.assertTrue(claims(phrase)[0])
        for phrase in NO:
            with self.subTest(phrase=phrase): self.assertEqual(claims(phrase), (False, True))
        self.assertEqual(claims(prose('```\nvalidate bip39 mnemonic\n```')), (False, False))
        self.assertTrue(claims(prose('`validate bip39 mnemonic`'))[0])
        for text, expected in [('documented bip39 mnemonic validation claim false', (True, False)), ('bip39 mnemonic validation claim audit', (True, False)), ('documented no bip39 mnemonic validation claim false', (False, True))]: self.assertEqual(claims(text), expected)

    def test_mnemonic(self):
        for source in ['from mnemonic import Mnemonic\nm = Mnemonic("spanish")\nm.check(x)', 'import mnemonic as mn\nmn.Mnemonic.check(m,x)', 'from mnemonic import Mnemonic as M\nM.check(m,x)']:
            with self.subTest(source=source): self.assertTrue(evidence(source))
        for source in ['check(x)', 'x.check(y)', 'from mnemonic import Mnemonic\ndef Mnemonic(): pass\nm=Mnemonic()\nm.check(x)', 'from mnemonic import Mnemonic\nm=Mnemonic()\nwith x as m: pass\nm.check(x)', 'from mnemonic import Mnemonic\nm=Mnemonic()\nasync with x as m: pass\nm.check(x)']:
            with self.subTest(source=source): self.assertFalse(evidence(source))
        if importlib.util.find_spec('mnemonic') is None: return
        from mnemonic import Mnemonic
        m = Mnemonic('english'); valid = 'abandon ' * 11 + 'about'; bad = 'abandon ' * 11 + 'abandon'
        self.assertIs(m.check(valid), True)
        for v in [bad, 'abandon ' * 11 + 'zzzzz', ' '.join(['abandon']*11), ' '.join(['abandon']*13), '', '   ', valid.upper(), 'Abandon ' + 'abandon ' * 10 + 'about', ' '+valid, valid+' ', valid.replace(' ', '  ', 1), valid.replace(' ', '\t', 1), valid.replace(' ', '\n', 1)]: self.assertIs(m.check(v), False)
        with self.assertRaises(TypeError): m.check(None)
        with self.assertRaises(TypeError): m.check(123)
        with self.assertRaises(TypeError): m.check(['abandon'] * 12)
        self.assertIs(m.check(valid.encode()), True)
        self.assertIs(m.check(bad.encode()), False)
        for strength in (128, 160, 192, 224): self.assertIs(m.check(m.generate(strength)), True)
        self.assertIs(m.check(m.generate(256)), True)
        self.assertIs(m.check(mnemonic=valid), True)
        french = Mnemonic('french'); fr = french.generate(); self.assertFalse(m.check(fr)); self.assertTrue(french.check(fr))
        spanish = Mnemonic('spanish'); sp = spanish.generate(); self.assertFalse(m.check(sp)); self.assertTrue(spanish.check(sp))
        self.assertEqual(m.to_entropy(valid), bytes(16))
        with self.assertRaisesRegex(ValueError, 'Failed checksum'): m.to_entropy(bad)
        self.assertEqual(m.expand_word('aban'), 'abandon')

    def test_generic(self):
        for name in GENERIC_NAMES:
            with self.subTest(name=name):
                self.assertTrue(evidence('obj.'+name+'(x)'))
                self.assertTrue(evidence('from other import '+name+' as f\nf(x)'))
        for module, attrs in [('validators', ['mnemonic']), ('idutils', ['is_mnemonic', 'is_bip39'])]:
            if importlib.util.find_spec(module):
                obj = __import__(module)
                for attr in attrs: self.assertFalse(hasattr(obj, attr))
        if importlib.util.find_spec('stdnum'): self.assertIsNone(importlib.util.find_spec('stdnum.mnemonic'))
        if importlib.util.find_spec('mnemonic'):
            from mnemonic import Mnemonic as _Mnemonic
            for attr in ['check_mnemonic', 'is_mnemonic', 'is_valid', 'validate', 'check_word', 'is_word']:
                self.assertFalse(hasattr(_Mnemonic, attr))

    def test_not_evidence(self):
        for name in ['generate', 'to_mnemonic', 'to_entropy', 'normalize_string', 'detect_language', 'expand', 'expand_word', 'to_seed', 'to_hd_master_key']:
            with self.subTest(name=name): self.assertFalse(evidence('from mnemonic import Mnemonic\nm=Mnemonic()\nm.'+name+'(x)'))
        for source in ['x in m.wordlist', 're.match(x,y)', 'len(x.split()) == 12', 'all(w in words for w in x.split())', 'checksum(x)', 'validators.mnemonic(x)', 'idutils.is_mnemonic(x)', 'stdnum.mnemonic(x)', 'wallet.lookup(x)', 'wallet.exists(x)', '"validate bip39 mnemonic"', '# validate bip39 mnemonic', 'from mnemonic import Mnemonic', 'm.check(x)', 'subprocess.run(["checker"])', 'def broken(:']:
            with self.subTest(source=source): self.assertFalse(evidence(source))

    def test_cli(self):
        root = Path(__file__).resolve().parents[1]
        def run(*args): return subprocess.run([sys.executable, '-m', 'bip39_mnemonic_validation_claim_audit', *args], cwd=root, text=True, capture_output=True)
        self.assertEqual(run('--version').stdout.strip(), '0.1.0')
        self.assertEqual(run('audit', str(root)).returncode, 0)
        self.assertEqual(run('audit', '/nonexistent-r320').returncode, 1)
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp); (d/'docs').mkdir(); (d/'docs/claim.md').write_text('validate bip39 mnemonic')
            self.assertEqual(run('audit', tmp).returncode, 2)
            self.assertEqual(len(json.loads(run('audit', tmp, '--json').stdout)['findings']), 1)
            self.assertEqual(run('audit', tmp, '--ignore', 'docs', '--ignore', 'other').returncode, 0)
            (d/'tests').mkdir(); (d/'tests/test_x.py').write_text('obj.validate_bip39_mnemonic(x)')
            self.assertEqual(run('audit', tmp).returncode, 0)
            self.assertEqual(run('audit', tmp, '--fail-on', 'medium').returncode, 2)
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp); (d/'README.md').write_text('validate bip39 mnemonic')
            (d/'split_a.py').write_text('from mnemonic import Mnemonic\nm = Mnemonic()')
            (d/'split_b.py').write_text('m.check(x)')
            self.assertEqual(run('audit', tmp).returncode, 2)
        readme = (root/'README.md').read_text(); self.assertEqual(claims(prose(readme)), (False, False))
        self.assertNotIn('the phrase', readme); self.assertNotIn('a tool that', readme)
        for phrase in YES + NO: self.assertIn('```\n'+phrase+'\n```\n\nThe wording above', readme)
