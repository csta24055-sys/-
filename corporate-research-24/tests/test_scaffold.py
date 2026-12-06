import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from check import inspect
class Scaffold(unittest.TestCase):
    def test_scaffold_valid(self):
        r=inspect();self.assertEqual(r['errors'],[]);self.assertEqual(r['companies'],24);self.assertEqual(r['reports'],50)
    def test_final_requires_research(self):
        # unconditional: while any task is unfinished, final mode must report errors
        from check import csvrows
        r=inspect('final')
        if any(t['status']!='done' for t in csvrows('registry/tasks.csv')): self.assertTrue(r['errors'])
    def test_all_tasks(self):
        self.assertGreaterEqual(inspect()['tasks'],767)

    def test_no_duplicate_reports(self):
        from check import csvrows
        rows=csvrows('registry/reports.csv')
        self.assertEqual(len(set(r['path'] for r in rows)),50)
    def test_dependency_structure(self):
        from check import csvrows
        rows=csvrows('registry/tasks.csv')
        for r in rows:
            if r['area']=='report': self.assertTrue(r['dependency'])
    def test_invalid_records_rejected(self):
        from check import records
        from unittest.mock import patch
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'bad.jsonl';p.write_text('not json\n{}\n',encoding='utf-8')
            errors=[]
            with patch('check.ROOT',Path(d)):
                self.assertEqual(records('bad.jsonl',['id'],errors),[])
            self.assertEqual(len(errors),2)
