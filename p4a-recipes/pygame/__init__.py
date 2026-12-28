from pythonforandroid.recipes.pygame import Pygame2Recipe


class Pygame261Recipe(Pygame2Recipe):
    # Pygame 2.1.0 ships generated C code that includes a Python header
    # removed from newer CPython versions. Build 2.6.1 from its source
    # archive and regenerate the C code with a modern Cython.
    version = "2.6.1"
    url = "https://github.com/pygame/pygame/archive/{version}.tar.gz"
    hostpython_prerequisites = ["setuptools", "cython>=3.1"]


recipe = Pygame261Recipe()
