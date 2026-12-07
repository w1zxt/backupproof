import unittest,tempfile,zipfile
from pathlib import Path
from backupproof.verify import verify,compare

class BackupTests(unittest.TestCase):
    def test_zip(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'a.zip'
            with zipfile.ZipFile(p,'w') as z:
                z.writestr('folder/a.txt','hello')
            r=verify(p)
            self.assertEqual(r['folder/a.txt']['size'],5)
            self.assertEqual(compare(r,r),{'missing':[],'added':[],'changed':[]})
    def test_traversal(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'a.zip'
            with zipfile.ZipFile(p,'w') as z:
                z.writestr('../bad','bad')
            with self.assertRaises(ValueError):
                verify(p)
