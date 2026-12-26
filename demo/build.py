"""Provide the two checksum-verified Meson archives and limit compiler memory."""
from pathlib import Path
import shutil

shutil.copytree("/opt/demo/packagecache", "subprojects/packagecache")
path = Path("pyproject.toml")
text = path.read_text()
key = "[tool.meson-python.args]"
assert text.count(key) == 1
path.write_text(text.replace(key, key + "\ncompile = ['-j2']\nsetup = ['-Doptimization=0']"))
