import sys
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parent/'virtuoso-ic-lab'/'scripts'))
import iclab


class Tests(unittest.TestCase):
    def test_probe(self):
        with TemporaryDirectory(dir='.') as tmp:
            d=Path(tmp)/'project_test'
            (d/'tech'/'sample'/'symbol').mkdir(parents=True)
            (d/'cds.lib').write_text('DEFINE gpdk045 ./tech\n')
            self.assertEqual(iclab.probe(tmp)['kits']['gpdk045'][0]['cells'],['sample'])

    def test_metrics(self):
        with TemporaryDirectory(dir='.') as tmp:
            files=[Path(tmp)/str(i) for i in (1,2)]
            for path,k in zip(files,[1,2]):
                path.write_text('hz,db\n{},6\n{},0\n'.format(k,k*100))
            r=iclab.compare(files)
            self.assertAlmostEqual(r['pre']['bw_hz'],10)
            self.assertAlmostEqual(r['unity_hz_change_pct'],100)

    def test_missing(self):
        self.assertIsNone(iclab.metrics([dict(hz=1,db=5),dict(hz=2,db=4)])['bw_hz'])

    def test_invalid(self):
        for f in [0,1,float('nan')]:
            with self.assertRaises(ValueError):
                iclab.metrics([dict(hz=1,db=6),dict(hz=f,db=0)])

    def test_scripts(self):
        self.assertIn('"r"',iclab.inspect_il('demo','amp','schematic'))
        self.assertIn('getData("a") - getData("b")',iclab.ocean('/work/psf','a','b'))
        with self.assertRaises(ValueError):
            iclab.ocean('/work/psf','a")')


if __name__=='__main__':
    unittest.main()
