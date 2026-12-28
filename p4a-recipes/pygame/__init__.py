from pathlib import Path

from pythonforandroid.recipes.pygame import Pygame2Recipe
from pythonforandroid.toolchain import current_directory


class Pygame261Recipe(Pygame2Recipe):
    version = "2.6.1"
    url = "https://github.com/pygame/pygame/archive/{version}.tar.gz"
    hostpython_prerequisites = ["setuptools", "cython>=3.1"]

    def prebuild_arch(self, arch):
        super().prebuild_arch(arch)
        with current_directory(self.get_build_dir(arch.arch)):
            sprite = Path("src_c/cython/pygame/_sprite.pyx")
            source = sprite.read_text()
            source = source.replace("        self.__dict__ = {}\n", "")
            sprite.write_text(source)


recipe = Pygame261Recipe()
