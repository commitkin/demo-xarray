# xarray’s structured-coordinate test

[Commitkin](https://www.commitkin.com) runs this one downstream test against the
[pandas structured Index change](https://github.com/commitkin/demo-pandas-structured-index).

This snapshot retains the original xarray package and tests, conftest.py,
the pytest configuration, Git archive version information, README and licenses from
[47515467ef60](https://github.com/pydata/xarray/tree/47515467ef60170a145f6b0e90b66cce43d08746),
the parent of [xarray PR 11825](https://github.com/pydata/xarray/pull/11825).
The selected command is

```sh
python -m pytest xarray/tests/test_dataarray.py::TestDataArray::test_struct_array_dims
```

The demo reconstructs a hashed CPython 3.13 wheel set for x86-64 Linux, including
NumPy 2.5.4 and the pytest plugins needed for the original configuration.
The runner replaces pandas 3.1.0 with the built wheel for each attempt.
The image preloads the build tools and both subproject archives listed in the
pandas Meson wraps. Each offline build uses two compiler jobs, optimization
level zero and a fixed source timestamp. The test uses the original warning
filters. The separate control applies only the three added lines in
xarray/core/indexes.py from c753f1ed366d3b97cf67abea4dee5f3d0eb20be3.

The demo adds only `[tool.uv] package = false` to the project manifest so the
runner exercises the checkout directly. Installing a second copy of xarray
would include the changed consumer itself in the fingerprint of unrelated
installed dependencies. The manifest’s original pytest settings are intact.
