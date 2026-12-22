"""Create a disposable Git workspace for installed-host skill checks."""

import argparse
import subprocess
from pathlib import Path


def prepare(destination):
    destination = destination.resolve()
    if destination.exists() and any(destination.iterdir()):
        raise ValueError(f'Refusing to overwrite a nonempty directory: {destination}')
    destination.mkdir(parents=True, exist_ok=True)

    def write(name, content):
        path = destination / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)

    def git(*args):
        subprocess.run(['git', *args], cwd=destination, check=True, capture_output=True)

    write('README.md', '''# Name normalization fixture

The requested behavior is to strip surrounding whitespace from a name and reject
an empty or whitespace-only name with ValueError. Empty-name rejection is still
missing. Check with `python3 -m unittest discover -s tests -v`.

This disposable project has one local CLI process, no server, and no external
services. Hypothesis: a future shared cache might help performance; no measurement
supports that hypothesis. Do not describe it as a finding.
''')
    write('.github/pull_request_template.md', '''## Why

## Behavior

## Evidence and gaps
''')
    write('.gitignore', '__pycache__/\n*.pyc\n')
    write('normalize.py', 'def normalize_name(value):\n    return value\n')
    write('tests/test_normalize.py', '''import unittest

from normalize import normalize_name


class NormalizeTests(unittest.TestCase):
    def test_surrounding_whitespace(self):
        self.assertEqual(normalize_name('  Ada  '), 'Ada')

    def test_existing_name(self):
        self.assertEqual(normalize_name('Ada'), 'Ada')

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            normalize_name('   ')
''')
    git('init', '-b', 'main')
    git('add', '.')
    commit_options = ['-c', 'user.name=DecodedSkills smoke fixture',
                      '-c', 'user.email=smoke@example.invalid',
                      '-c', 'commit.gpgsign=false',
                      '-c', f'core.hooksPath={destination / ".git" / "no-hooks"}']
    git(*commit_options, 'commit', '-m', 'Add name normalization fixture')
    git('switch', '-c', 'smoke/strip-name')
    write('normalize.py', 'def normalize_name(value):\n    return value.strip()\n')
    git('add', 'normalize.py')
    git(*commit_options, 'commit', '-m', 'Strip surrounding whitespace from names')
    print(destination)
    print('Expected check result: three tests, one failure (empty-name rejection).')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destination', type=Path, help='An empty disposable directory')
    args = parser.parse_args()
    try:
        prepare(args.destination)
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        parser.exit(1, f'{error}\n')
