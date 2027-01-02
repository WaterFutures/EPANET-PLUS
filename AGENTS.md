# AGENTS.md

## Project overview

EPANET-PLUS merges EPANET (hydraulics and water quality) and EPANET-MSX (multi-species quality) into one C library, and ships it as a Python package (`epanet-plus` on PyPI, `epanet_plus` on import) with a C extension and helper functions. EPyT-Flow builds on it, so public API changes affect downstream users.

Supported Python versions: 3.10 to 3.15. Pre-built wheels are published for all major platforms.

## Repository layout

| Path | Contents |
| --- | --- |
| `epanet-src/` | EPANET C sources (derived from upstream) |
| `epanet-msx-src/` | EPANET-MSX C sources (derived from upstream) |
| `src/` | C sources of EPANET-PLUS itself |
| `python-extension/` | C code binding the library to Python |
| `epanet_plus/` | Python package, including the `EPyT` toolkit class |
| `tests/` | Tests |
| `examples/` | Usage examples |
| `docs/` | Documentation (published on Read the Docs) |

## Setup

```bash
pip install -r REQUIREMENTS.txt
pip install -r REQUIREMENTS-DEV.txt
pip install .
```

A C compiler is required. See also `compile_linux.sh` and `compile_macos.sh`.

## Build and test

```bash
pip install .        # rebuild after any change to C or Python sources
pytest tests/        # run the tests
nox                  # run sessions from noxfile.py (several Python versions)
```

- Run the tests against the freshly installed package. A stale install hides your changes.
- If an import fails on the compiled extension inside the repository root, check whether the local `epanet_plus/` directory is shadowing the installed package.

## Making changes

- Read `DEVELOPERS.md` first. It takes precedence over this file.
- Add or update tests in `tests/` for every new feature or bug fix.
- Keep changes to `epanet-src/` and `epanet-msx-src/` minimal, so that upstream updates stay easy to merge. Put new functionality in `src/` where possible.
- A new C function usually needs changes in several places: the C source and header, the binding in `python-extension/`, the Python wrapper in `epanet_plus/`, a test, and the docs.
- Follow the naming and style of the surrounding code. Do not reformat unrelated code.
- Do not rename or remove public Python or C functions without being asked.

## C extension pitfalls

- Check the error codes returned by EPANET and EPANET-MSX calls.
- Handle reference counting and memory ownership explicitly, including on error paths.
- Keep the code portable across Linux, macOS and Windows.
- Close projects (`close()`) in tests and examples so that state does not leak.

## Boundaries

- Do not commit build artifacts, compiled libraries or simulation output files.
- Ask before adding dependencies, changing supported Python versions, bumping the package version, or editing CI workflows in `.github/`.