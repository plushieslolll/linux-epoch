import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name('linux-epoch.py')

class Cases(unittest.TestCase):
    def check(self, args, data, expected):
        result = subprocess.run([sys.executable, SCRIPT, *args], input=data,
                                capture_output=True, text=True)
        if expected is None:
            self.assertNotEqual(result.returncode, 0)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), expected)

    def test_examples(self):
        self.check(['0'], '', '1970-01-01T00:00:00+00:00')
        self.check(['1970-01-01T01:00:00+01:00'], '', '0')
        self.check(['--ms', '1970-01-01T00:00:00.123Z'], '', '123')
        self.check(['2020-01-01'], '', None)

if __name__ == '__main__':
    unittest.main()
