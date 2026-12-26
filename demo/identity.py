"""Record which pandas wheel the test environment actually imports."""
from hashlib import file_digest
from importlib.metadata import distribution
import json
from pathlib import Path
import pandas

dist = distribution("pandas")
digest = json.loads(dist.read_text("direct_url.json"))["archive_info"]["hashes"]["sha256"]
with Path("/inputs/change.whl").open("rb") as wheel:
    assert digest == file_digest(wheel, "sha256").hexdigest()
assert Path(pandas.__file__).resolve() == dist.locate_file("pandas/__init__.py").resolve()
print("pandas", pandas.__version__, pandas.__git_version__, pandas.__file__, "sha256", digest, flush=True)
