from setuptools import setup
from Cython.Build import cythonize
import os

# Select the core files to compile into binary
files_to_compile = [
    "src/core/commander.py",
    "src/core/security.py",
    "src/core/stego.py",
    "src/pipeline/swarm.py",
    "src/pipeline/optimizer.py"
]

# Rename .py to .pyx for compilation (simulated logic)
# In reality, we keep them as .py and let cythonize handle it

setup(
    name="Citadel-Sin-Vision-Core",
    ext_modules=cythonize(
        files_to_compile,
        compiler_directives={'language_level': "3", 'always_allow_keywords': True}
    ),
    script_args=["build_ext", "--inplace"]
)
