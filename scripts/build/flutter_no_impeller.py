"""Turn Impeller off in a Flutter app's AndroidManifest.xml, for the test APK only.

GitHub's runners have no GPU, so the emulator renders with SwiftShader; Flutter's
Impeller backend (OpenGLES) crashes that emulator within minutes (SIGSEGV in the
emulator process, the device just disappears from adb). Skia renders the same
screens without the crash. The app's own repository is not touched: this edits the
checkout the workflow builds from. Opt out with FLUTTER_KEEP_IMPELLER=1.
Usage: python3 flutter_no_impeller.py android/app/src/main/AndroidManifest.xml
"""
import re
import sys

path = sys.argv[1]
text = open(path, encoding="utf-8").read()
key = "io.flutter.embedding.android.EnableImpeller"
pattern = re.compile(r'(<meta-data\s+android:name="' + re.escape(key) + r'"\s+android:value=")[^"]*(")', re.S)
if pattern.search(text):
    text = pattern.sub(r"\1false\2", text)
else:
    text = re.sub(r"(<application\b[^>]*>)", r'\1\n        <meta-data android:name="' + key + '" android:value="false" />', text, count=1)
open(path, "w", encoding="utf-8").write(text)
print("Impeller off for the test APK (SwiftShader emulator)")
