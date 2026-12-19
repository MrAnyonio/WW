[app]
title = Focus and Wellness
package.name = focuswellness
package.domain = org.jon
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
source.exclude_dirs = tests,.buildozer,bin,.github,__pycache__
version = 0.1

# Stable combination: python-for-android "master" + Kivy 2.3.0
requirements = python3,kivy==2.3.0

# Icons and splash live in ./assets
icon.filename = %(source.dir)s/assets/icon.png
icon.adaptive_foreground.filename = %(source.dir)s/assets/icon_foreground.png
icon.adaptive_background.filename = %(source.dir)s/assets/icon_background.png
presplash.filename = %(source.dir)s/assets/presplash.png
# Matches the cream splash image so there are no black borders
android.presplash_color = #F6F4F1

orientation = portrait
fullscreen = 0

# Vibration is used for the timer chime / eye reminder
android.permissions = VIBRATE

android.api = 33
android.minapi = 21
android.ndk = 25b
android.accept_sdk_license = True

# Stable python-for-android branch (needs host Python <= 3.12)
p4a.branch = master

android.archs = arm64-v8a
android.allow_backup = True

[buildozer]
log_level = 2
warn_on_root = 1
