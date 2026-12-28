"""Android entry point for HORIZON RUSH."""
# Buildozer packages Python modules as bytecode on Android.
# Import the game module instead of runpy.run_path(), which expects a .py file.
import horizon_rush  # noqa: F401
