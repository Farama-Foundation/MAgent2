import os
import platform
import subprocess
from pathlib import Path

import setuptools
from setuptools import Extension
from setuptools.command.build_ext import build_ext


def get_version():
    """Gets the magent2 version."""
    path = "magent2/__init__.py"
    with open(path) as file:
        lines = file.readlines()

    for line in lines:
        if line.startswith("__version__"):
            return line.strip().split()[-1].strip().strip('"')
    raise RuntimeError("bad version data in __init__.py")


class CMakeBuild(build_ext):
    def build_extension(self, ext):
        if platform.system() not in ("Darwin", "Linux", "Windows"):
            raise RuntimeError("unsupported system: " + platform.system())

        # Use setuptools' exact filename for both wheels and editable installs.
        # CMake treats shared libraries as runtime outputs on Windows.
        output = Path(self.get_ext_fullpath(ext.name)).resolve()
        cfg = "Debug" if self.debug else "Release"
        subprocess.check_call(
            [
                "cmake",
                "-S",
                ".",
                "-B",
                self.build_temp,
                f"-DCMAKE_BUILD_TYPE={cfg}",
                f"-DCMAKE_LIBRARY_OUTPUT_DIRECTORY_{cfg.upper()}={output.parent}",
                f"-DCMAKE_RUNTIME_OUTPUT_DIRECTORY_{cfg.upper()}={output.parent}",
                f"-DMAGENT_PYTHON_FILENAME={output.name}",
            ]
        )
        build_env = os.environ.copy()
        build_env.setdefault("CMAKE_BUILD_PARALLEL_LEVEL", str(os.cpu_count() or 1))
        subprocess.check_call(
            [
                "cmake",
                "--build",
                self.build_temp,
                "--config",
                cfg,
                "--target",
                "magent",
            ],
            env=build_env,
        )
        if not output.is_file():
            raise FileNotFoundError(f"CMake did not produce the extension at {output}")


setuptools.setup(
    name="magent2",
    version=get_version(),
    packages=setuptools.find_packages(),
    ext_modules=[Extension("magent2.libmagent", sources=[])],
    cmdclass={"build_ext": CMakeBuild},
)
