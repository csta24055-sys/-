"""Fixture-based regression tests for check.py and merge_inbox.py (run on a temporary copy)."""
import csv, json, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]


def run(root, *args):
    p = subprocess.run([sys.executable, *args], cwd=root, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def jl(path, rows):
    with open(path, 'a', encoding='utf-8') as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')


class Copy(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / 'repo'
        shutil.copytree(REPO, self.root, ignore=shutil.ignore_patterns('__pycache__', 'raw'))
        (self.root / 'evidence/raw').mkdir(exist_ok=True)
        # start from empty ledgers so tests are independent of research progress
        for p in ['evidence/sources.jsonl', 'evidence/reviews.jsonl', 'evidence/claims.jsonl', 'evidence/metrics.jsonl',
                  'evidence/hypotheses.jsonl', 'evidence/validations.jsonl', 'shared/transfers.jsonl',
                  'shared/counterexamples.jsonl', 'control/merge_log.jsonl']:
            (self.root / p).write_text('', encoding='utf-8')
        (self.root / 'control/freeze_log.csv').write_text('task_id,path,sha256,frozen_at\n', encoding='utf-8')
        # reset per-company outputs written by research waves back to scaffold state
        for snap in self.root.glob('companies/*/*/independent_snapshot/snapshot_v*.md'):
            snap.unlink()
        for cand in self.root.glob('companies/*/identity_candidates'):
            shutil.rmtree(cand)
        for area in self.root.glob('companies/*/*/areas/*.md'):
            area.write_text('# area\n状態：未開始\n', encoding='utf-8')
        # identities and formal reports back to scaffold state
        comps = json.loads((self.root / 'config/companies.json').read_text(encoding='utf-8'))
        for c in comps:
            (self.root / f'companies/{c["id"]}/identity.json').write_text(json.dumps(
                {'company_id': c['id'], 'display_name': c.get('display_name'), 'status': 'unverified', 'legal_name': None,
                 'entity_identifiers': [], 'boundaries': [], 'source_ids': []}, ensure_ascii=False), encoding='utf-8')
            c['identity_status'] = 'unverified'
        (self.root / 'config/companies.json').write_text(json.dumps(comps, ensure_ascii=False, indent=1), encoding='utf-8')
        secs = json.loads((self.root / 'config/report_sections.json').read_text(encoding='utf-8'))['sections']
        for r in csv.DictReader(open(self.root / 'registry/reports.csv', encoding='utf-8')):
            key = f'{r["layer"]}_{"ALL" if r["company_id"] == "ALL" else "individual"}'
            (self.root / r['path']).write_text('# scaffold\n\n状態：未開始（ひな型）\n\n' + ''.join(f'## {h}\n\n' for h in secs[key]), encoding='utf-8')
        inbox = self.root / 'control/inbox'
        for p in inbox.iterdir():
            if p.is_dir():
                shutil.rmtree(p)

    def tearDown(self):
        self.tmp.cleanup()

    def check(self, mode='scaffold'):
        code, out = run(self.root, 'tools/check.py', '--mode', mode, '--max-errors', '100000')
        return code, json.loads(out[:out.rfind('}') + 1])

    def inbox(self, task, manifest, files):
        d = self.root / 'control/inbox' / task
        d.mkdir(parents=True)
        for name, rows in files.items():
            if isinstance(rows, str):
                (d / name).parent.mkdir(parents=True, exist_ok=True)
                (d / name).write_text(rows, encoding='utf-8')
            else:
                jl(d / name, rows)
        (d / 'manifest.json').write_text(json.dumps(manifest), encoding='utf-8')


SRC = {'id': 'S-TEPCO-G-001', 'title': 't', 'locator': 'https://www.example.go.jp/a/', 'publisher': 'p',
       'published_at': '2025-06-27', 'period': 'FY2024', 'retrieved_at': '2026-12-06', 'company_ids': ['TEPCO'],
       'kind': 'securities_report', 'origin_family': 'edinet', 'access_status': 'partial', 'storage_permission': 'index_only'}
CLAIM = {'id': 'C-TEPCO-G-001', 'company_id': 'TEPCO', 'layer': 'general', 'statement': 's', 'kind': 'fact',
         'evidence': [{'source_id': 'S-TEPCO-G-001', 'location': 'p.1', 'relation': 'support',
                       'weights': {'reliability': 3}}], 'limitations': ''}
HYP = {'id': 'H-TEPCO-G-01', 'company_ids': ['TEPCO'], 'layer': 'general', 'statement': 'h', 'variables': [],
       'predictions': [], 'falsifier': 'f', 'claim_ids': ['C-TEPCO-G-001'], 'version': 1, 'status': 'candidate',
       'registered_at': '2026-12-06'}
MAN = {'task_id': 'TEPCO-general-W1', 'namespace': 'TEPCO-G', 'company_id': 'TEPCO', 'layer': 'general',
       'complete': True, 'read_shared': False, 'completes_tasks': ['TEPCO-general-history']}


class TestMerge(Copy):
    def test_merge_freeze_dedup_and_refusals(self):
        self.inbox('TEPCO-general-W1', MAN, {'sources.jsonl': [SRC], 'claims.jsonl': [CLAIM], 'hypotheses.jsonl': [HYP],
                                             'independent_snapshot.md': '# snapshot\n独立考察\n', 'areas/history.md': '# 沿革\n事実\n'})
        code, out = run(self.root, 'tools/merge_inbox.py', 'TEPCO-general-W1')
        self.assertEqual(code, 0, out)
        self.assertEqual(self.check()[1]['errors'], [])
        self.assertIn('独立考察', (self.root / 'companies/TEPCO/general/independent_snapshot/snapshot_v1.md').read_text(encoding='utf-8'))
        # re-merge refused
        self.assertNotEqual(run(self.root, 'tools/merge_inbox.py', 'TEPCO-general-W1')[0], 0)
        # same original from another worker -> duplicate_of
        s2 = dict(SRC, id='S-TEPCO-E-001', locator='http://example.go.jp/a')
        m2 = dict(MAN, task_id='TEPCO-equipment-W1', namespace='TEPCO-E', layer='equipment', completes_tasks=[])
        self.inbox('TEPCO-equipment-W1', m2, {'sources.jsonl': [s2]})
        self.assertEqual(run(self.root, 'tools/merge_inbox.py', 'TEPCO-equipment-W1')[0], 0)
        rows = [json.loads(l) for l in (self.root / 'evidence/sources.jsonl').read_text(encoding='utf-8').splitlines() if l]
        self.assertEqual(rows[1].get('duplicate_of'), 'S-TEPCO-G-001')
        # tampering with a frozen snapshot is detected
        with open(self.root / 'companies/TEPCO/general/independent_snapshot/snapshot_v1.md', 'a', encoding='utf-8') as f:
            f.write('edited after freeze\n')
        self.assertTrue(any('frozen snapshot modified' in e for e in self.check()[1]['errors']))

    def test_all_or_nothing_and_namespace(self):
        bad = dict(CLAIM, id='C-KEPCO-G-001')  # wrong namespace for this task
        self.inbox('TEPCO-general-W1', MAN, {'sources.jsonl': [SRC], 'claims.jsonl': [bad]})
        code, out = run(self.root, 'tools/merge_inbox.py', 'TEPCO-general-W1')
        self.assertNotEqual(code, 0)
        self.assertEqual((self.root / 'evidence/sources.jsonl').read_text(encoding='utf-8'), '')

    def test_incomplete_manifest_and_snapshot_independence(self):
        self.inbox('TEPCO-general-W1', dict(MAN, complete=False), {'sources.jsonl': [SRC]})
        self.assertNotEqual(run(self.root, 'tools/merge_inbox.py', 'TEPCO-general-W1')[0], 0)
        m = dict(MAN, task_id='TEPCO-general-W1b', read_shared=True)
        self.inbox('TEPCO-general-W1b', m, {'independent_snapshot.md': 'x'})
        self.assertNotEqual(run(self.root, 'tools/merge_inbox.py', 'TEPCO-general-W1b')[0], 0)


class TestCheck(Copy):
    def test_type_confusion_reports_errors_without_crash(self):
        jl(self.root / 'shared/transfers.jsonl', [{'id': 'X-PWR-G-001', 'hypothesis_id': ['H-1'], 'origin': 'TEPCO',
                                                    'destination': 'KEPCO', 'status': 'proposed', 'validation_ids': 'V-1',
                                                    'affected_reports': []}])
        code, r = self.check()
        self.assertNotEqual(code, 0)
        self.assertTrue(any('must be' in e for e in r['errors']))

    def test_fake_complete_final_fails(self):
        rows = list(csv.DictReader(open(self.root / 'registry/tasks.csv', encoding='utf-8')))
        for t in rows:
            t['status'] = 'done'
        with open(self.root / 'registry/tasks.csv', 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n'); w.writeheader(); w.writerows(rows)
        reps = list(csv.DictReader(open(self.root / 'registry/reports.csv', encoding='utf-8')))
        for r in reps:
            r.update(status='done', reviewer='same', author='same', evidence_ids='X-1')
            p = self.root / r['path']
            p.write_text(p.read_text(encoding='utf-8').replace('状態：未開始（ひな型）', ''), encoding='utf-8')
        with open(self.root / 'registry/reports.csv', 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(reps[0]), lineterminator='\n'); w.writeheader(); w.writerows(reps)
        code, r = self.check('final')
        self.assertNotEqual(code, 0)
        text = '\n'.join(r['errors'])
        for needle in ('empty section', 'unverified identity', 'self-review', 'no frozen independent snapshot'):
            self.assertIn(needle, text)

    def test_stage_dependencies(self):
        rows = {t['task_id']: t for t in csv.DictReader(open(self.root / 'registry/tasks.csv', encoding='utf-8'))}
        self.assertIn('TEPCO-general-model', rows['TEPCO-general-report']['dependency'])
        self.assertIn('XFER-general-CROSS', rows['TEPCO-general-validation']['dependency'])
        self.assertIn('AUDIT-equipment-individual', rows['ALL-equipment-report']['dependency'])


if __name__ == '__main__':
    unittest.main()
