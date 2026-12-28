[app]
title = HORIZON RUSH
package.name = horizonrush
package.domain = org.horizonrush
source.dir = .
source.include_exts = py,png,txt,md
version = 1.0
requirements = python3==3.11.5,pygame==2.1.0
orientation = landscape
fullscreen = 1
android.api = 35
android.minapi = 24
android.archs = arm64-v8a
android.accept_sdk_license = True
p4a.bootstrap = sdl2
p4a.branch = v2024.01.21

[buildozer]
log_level = 2
warn_on_root = 1
