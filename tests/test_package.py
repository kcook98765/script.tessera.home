import subprocess
import sys
import unittest
from pathlib import Path, PurePosixPath
from tempfile import TemporaryDirectory
from zipfile import ZipFile


class PackageTests(unittest.TestCase):
    def test_repository_zip_uses_canonical_timestamps_and_only_current_entry_scripts(self):
        root = Path(__file__).resolve().parents[1]
        with TemporaryDirectory() as directory:
            subprocess.run(
                [sys.executable, "-B", str(root / "tools/package.py"), "--output-dir", directory],
                check=True,
                capture_output=True,
            )
            archive, = Path(directory).glob("script.tessera.home-*.zip")
            with ZipFile(archive) as entries:
                timestamps = {member.date_time for member in entries.infolist()}
                scripts = {p.name for p in map(PurePosixPath, entries.namelist())
                           if len(p.parts) == 2 and p.suffix == '.py'}
        self.assertEqual(timestamps, {(1980, 1, 1, 0, 0, 0)})
        self.assertEqual(scripts, {'default.py', 'add_to_tessera.py'})
