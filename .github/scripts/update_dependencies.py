"""Pin each "package==x.y.z" in setup.py to its latest version and regenerate requirements.txt.

Run it with a fresh venv's python (e.g. `venv/bin/python`), as requirements.txt freezes that venv.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT_PATH = Path(__file__).resolve().parents[2]
SETUP_PATH = ROOT_PATH / 'setup.py'
REQUIREMENTS_PATH = ROOT_PATH / 'requirements.txt'
REQUIREMENT_PATTERN = re.compile(r"'(?P<name>[A-Za-z0-9._-]+)==[^']+'")


def pip(*args):
    return subprocess.check_output([sys.executable, '-m', 'pip', *args], text=True)


def normalize(name):
    return re.sub(r'[-_.]+', '-', name).lower()


def install_latest(names):
    pip('install', '--upgrade', 'setuptools', *names)
    freeze = pip('freeze', '--all', '--exclude', 'pip').splitlines()

    return {normalize(name): version for name, version in (line.split('==') for line in freeze)}


def main():
    setup = SETUP_PATH.read_text()
    versions = install_latest(match['name'] for match in REQUIREMENT_PATTERN.finditer(setup))

    def pin_requirement(match):
        return f"'{match['name']}=={versions[normalize(match['name'])]}'"

    SETUP_PATH.write_text(REQUIREMENT_PATTERN.sub(pin_requirement, setup))

    requirements = [f'{name}=={version}\n' for name, version in sorted(versions.items())]
    REQUIREMENTS_PATH.write_text(''.join(requirements))


if __name__ == '__main__':
    main()
