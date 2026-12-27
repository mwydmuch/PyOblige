# PyOblige development

Do not use the `codex/` prefix for GitHub branches.

## Build from source

To install this checkout, activate a Python 3.11+ virtual environment. You also
need a C++14 compiler and zlib development files. The Python build backend
supplies CMake 3.24 or newer and Ninja as needed.

On Debian or Ubuntu, install the build dependencies with
`sudo apt-get install g++ zlib1g-dev`. On macOS, use Apple silicon with an ARM64
Python installation and install the Xcode Command Line Tools with `xcode-select --install`.

For Windows, use [MSYS2](https://www.msys2.org/) and a Python installation that
matches the target architecture. On x64, run this in the UCRT64 terminal.

```sh
pacman -S mingw-w64-ucrt-x86_64-gcc mingw-w64-ucrt-x86_64-zlib
```

On ARM64, run this in the CLANGARM64 terminal.

```sh
pacman -S mingw-w64-clang-aarch64-clang mingw-w64-clang-aarch64-libc++ mingw-w64-clang-aarch64-zlib
```

In PowerShell, set the build environment for your MSYS2 installation.

```powershell
if ($env:PROCESSOR_ARCHITECTURE -eq "ARM64") {
    $env:CMAKE_PREFIX_PATH = "C:\msys64\clangarm64"
    $env:CXX = "aarch64-w64-mingw32-clang++"
} else {
    $env:CMAKE_PREFIX_PATH = "C:\msys64\ucrt64"
    $env:CXX = "g++"
}
$env:PATH = "$env:CMAKE_PREFIX_PATH\bin;$env:PATH"
$env:CMAKE_GENERATOR = "Ninja"
```

From the repository root, build and install the package in the active environment.

```sh
python -m pip install .
```

## Pre-commit checks

Install the Git hook once per checkout and run the checks on all tracked files.

```sh
python -m pip install pre-commit
pre-commit install
pre-commit run --all-files
```

GitHub Actions runs the same checks on pull requests and pushes to `master`.
The hooks skip the bundled OBLIGE sources and original text files.

## Run tests

The tests import the installed `oblige` package. Reinstall it after changing the
Python wrapper, native code or bundled data so the tests exercise your changes.

```sh
python -m unittest discover -s tests -v
```

The integration tests run the bundled generator and write Doom and Doom II WADs
to temporary directories. They run without a display or FLTK.

The `tests.yml` workflow builds wheels from the source distribution and tests each
installed wheel on Python 3.11–3.15 across Linux (x86-64 and ARM64), macOS (Apple
silicon) and Windows (x64 and ARM64). It runs on branch pushes and pull requests.
For releases, `publish.yml` calls the same workflow and publishes its artifacts
only after all tests pass.

## Check distributions

Build the source archive and a local wheel, then validate their PyPI metadata.

```sh
python -m pip install build twine
python -m build
python -m twine check --strict dist/*
```
