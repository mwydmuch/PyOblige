# PyOblige development

Do not use the `codex/` prefix for GitHub branches.

## Build from source

To install this checkout, activate a Python 3.11+ virtual environment. You also
need a C++14 compiler and zlib development files. The Python build backend
supplies CMake 3.24 or newer and Ninja as needed.

On Debian or Ubuntu, install the build dependencies with
`sudo apt-get install g++ zlib1g-dev`. On macOS, install the Xcode Command Line
Tools with `xcode-select --install`.

For Windows, install the GCC and zlib packages in an [MSYS2](https://www.msys2.org/)
UCRT64 terminal.

```sh
pacman -S mingw-w64-ucrt-x86_64-gcc mingw-w64-ucrt-x86_64-zlib
```

Then configure PowerShell for a standard MSYS2 installation and use 64-bit Python.

```powershell
$env:CMAKE_PREFIX_PATH = "C:\msys64\ucrt64"
$env:PATH = "$env:CMAKE_PREFIX_PATH\bin;$env:PATH"
$env:CMAKE_GENERATOR = "Ninja"
$env:CXX = "g++"
```

From the repository root, build and install the package in the active environment.

```sh
python -m pip install .
```

## Run tests

The tests import the installed `oblige` package. Reinstall it after changing the
Python wrapper, native code or bundled data so the tests exercise your changes.

```sh
python -m unittest discover -s tests -v
```

The integration tests run the bundled generator and write Doom and Doom II WADs
to temporary directories. They run without a display or FLTK.

GitHub Actions builds wheels from the source distribution and tests each installed
wheel on Python 3.11–3.15 across Linux (x86-64 and ARM64), macOS (Intel and Apple
silicon) and Windows (x64).

## Check distributions

Build the source archive and a local wheel, then validate their PyPI metadata.

```sh
python -m pip install build twine
python -m build
python -m twine check --strict dist/*
```
