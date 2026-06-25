from setuptools import setup
from pybind11.setup_helpers import Pybind11Extension, build_ext

# Define the C++ extension
ext_modules = [
    Pybind11Extension(
        "engine",               # The name of the module you will import
        ["engine.cpp"],         # The C++ source file
    ),
]

setup(
    name="engine",
    ext_modules=ext_modules,
    cmdclass={"build_ext": build_ext},
)