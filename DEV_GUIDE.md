# Checking C++ changes

Pull requests and pushes to `main` run two lint checks. `clang-format` checks the
layout of tracked C++ sources and headers. `clang-tidy` runs the Clang static
analyzer and checks for common bugs and performance issues. It reads the
compiler flags from CMake and checks headers through the sources that include
them. Warnings fail the check.

The [Linux Clang job](.github/workflows/build-test-publish.yml) also runs the
native tests and the full Python suite with AddressSanitizer and
UndefinedBehaviorSanitizer. It builds both targets in Debug mode and stages
a copy of the Python package under `build/clang-sanitizers`. Run Python from
that directory so it imports the instrumented library. The job preloads
Clang's ASan runtime because Python loads the library through `ctypes`.
Only the Python step uses [LeakSanitizer suppressions](.github/lsan.supp)
for allocations retained by pygame-ce and its bundled SDL and HarfBuzz
libraries. The native tests run without suppressions. The wheel and release
jobs use their usual compiler settings and artifacts.

## Run the checks locally

From the repository root, use a Python virtual environment and a C++11
compiler. Choose a Makefiles or Ninja generator so CMake writes
`compile_commands.json`. The debug build keeps the native test assertions
enabled.

```bash
python -m pip install cmake clang-format==22.1.8 clang-tidy==22.1.8
git ls-files -z -- '*.cpp' '*.cc' '*.cxx' '*.h' '*.hpp' '*.hh' '*.hxx' |
  xargs -0 clang-format --dry-run --Werror

cmake -S . -B build -DCMAKE_BUILD_TYPE=Debug -DCMAKE_EXPORT_COMPILE_COMMANDS=ON
clang-tidy --verify-config
git ls-files -z -- '*.cpp' '*.cc' '*.cxx' |
  xargs -0 -n 1 -P 2 clang-tidy --quiet -p build
cmake --build build --target testlib --parallel 2
./build/testlib
```

On macOS, if clang-tidy cannot find system headers, add
`-DCMAKE_OSX_SYSROOT="$(xcrun --show-sdk-path)"` to the CMake configure command.

## Check one file

After configuring CMake, apply the repository style to the file you changed
and run clang-tidy on it. For a header change, run clang-tidy on a source file
that includes the header.

```bash
clang-format -i src/gridworld/Map.cc
clang-tidy -p build src/gridworld/Map.cc
```
