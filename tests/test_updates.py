import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
import advance
import sync
from build_release import build

class Updates(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for folder in ('references','data'):
            shutil.copytree(ROOT/folder, self.root/folder)
        shutil.copy(ROOT/'CHANGELOG.md', self.root)
        old = advance.read_json(ROOT/'data/source-snapshot.json')
        self.report = dict(old=old, observed=dict(old,commit='e'*40), key='pending',
                           changed=True, checked_at='2030-01-01T01:02:03+00:00', compare='test',
                           files=[dict(path=advance.PARAMS,before='before',after='after')])
        # Synthetic parameter file with the current anchor locations and defaults.
        import re
        rules = {r['id']:r['explanation'] for r in advance.read_json(ROOT/'data/algorithm-rules.json')}
        values = re.findall(r'[0-9.]+(?=[, ]|$)',rules['XA-009'].split('These')[0].strip().rstrip('.'))
        values += [rules['XA-015'].split('default of ')[1].split()[0],
                   rules['XA-014'].split('default is ')[1].split('. ')[0]]
        lines = ['']*310
        for (symbol,key),number,i in zip(advance.FIELDS,values,[5,10,47,41,236,302],strict=True):
            lines[i-2] = ('param!(' if i!=47 else '')
            lines[i-1] = ('param!(' if i==47 else '    ')+f'{symbol}, f64, "rust_home_mixer_{key}", {number});'
        lines[265] = 'AuthorDiversityDecay,'
        self.before = '\n'.join(lines)
        self.after = self.before.replace('reply_weight", '+values[1], 'reply_weight", '+('6' if values[1]!='6' else '8'))

    def apply(self,after):
        return advance.advance(self.report,self.root,dict(before=self.before,after=after).__getitem__)

    def test_numeric(self):
        self.assertEqual(self.apply(self.after),'updated')
        self.assertIn('e'*40, (self.root/'references/ranking.md').read_text())
        self.assertNotEqual((self.root/'references/claims.zh-CN.md').read_bytes(),
                            (ROOT/'references/claims.zh-CN.md').read_bytes())
        self.assertEqual(advance.read_json(self.root/'data/source-snapshot.json'),self.report['observed'])

    def test_mixed(self):
        self.assertEqual(self.apply(self.after+' changed logic'),'review')
        self.assertEqual(advance.read_json(self.root/'data/source-snapshot.json'),self.report['old'])
        self.assertEqual(advance.read_json(self.root/'data/algorithm-version.json')['pending_updates'],['pending'])

    def test_extra_file(self):
        self.report['files'].append({'path':'other.rs'})
        self.assertEqual(self.apply(self.after),'review')

    def test_cache(self):
        build(self.root)
        local = advance.read_json(self.root/'knowledge.json')
        remote = dict(local, version=dict(local['version'],last_verified_at='2030-01-01T00:00:00Z'))
        path = self.root/'cache'
        self.assertEqual(sync.sync(local,path,lambda:remote,0),(remote,'synced'))
        self.assertEqual(sync.sync(local,path,lambda:self.fail('repeat'),1),(remote,'cached'))
        self.assertEqual(sync.sync(local,path,lambda:local,86401),(remote,'older-feed-ignored'))
        self.assertEqual(sync.sync(local,path,lambda:{},86402),(remote,'offline-or-invalid'))
        self.assertEqual(sync.sync(local,path,lambda:dict(remote,rules=[]),86403),(remote,'offline-or-invalid'))

    def test_portable(self):
        build(self.root)
        md = next(self.root.glob("x-algorithm-knowledge-*.md"))
        content = md.read_text()
        for phrase in ['Every draft','entire review silently',sync.URL,'XA-014','XA-027']:
            self.assertIn(phrase,content)
