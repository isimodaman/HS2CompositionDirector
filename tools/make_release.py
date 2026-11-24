# -*- coding: utf-8 -*-
"""
Build the release archive / 配布物（zip）を作る。

    dotnet build "Composition Director/Composition Director.csproj" -c Release --no-incremental
    python tools/make_release.py

The archive is laid out so that its contents can be copied into the game folder as is.
zip の中は、解凍した中身をゲームのフォルダへそのままコピーすれば正しい場所に入る並び。

    BepInEx/plugins/CompositionDirector/Composition Director.dll
    README_CompositionDirector.md    not needed in the game folder / ゲームのフォルダには不要
    LICENSE                          not needed in the game folder / ゲームのフォルダには不要

Output: release/CompositionDirector_v<version>.zip (not tracked by Git / Git には入れない).
The version is taken from VersionInfo.PluginVersion in the source.
版数はソースの VersionInfo.PluginVersion から取る。
"""
import hashlib
import os
import re
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJ = os.path.join(ROOT, 'Composition Director')
SOURCE = os.path.join(PROJ, 'CompositionDirector.cs')
ASSEMBLY_INFO = os.path.join(PROJ, 'Properties', 'AssemblyInfo.cs')
DLL = os.path.join(PROJ, 'bin', 'Release', 'Composition Director.dll')

# Links in the README that point into the repository do not work inside the archive.
# zip の中ではリポジトリ内へのリンクが切れるので、GitHub の URL に直す。
REPO_URL = 'https://github.com/isimodaman/HS2CompositionDirector/blob/main/'
REPO_LINKS = ['Composition%20Director/lib/README.md']


def fail(message):
    sys.exit('make_release: ' + message)


def read_text(path):
    with open(path, encoding='utf-8-sig') as f:
        return f.read()


source_text = read_text(SOURCE)
m = re.search(r'PluginVersion = "([\d.]+)"', source_text)
if not m:
    fail('PluginVersion not found in %s' % SOURCE)
version = m.group(1)

# AssemblyInfo is kept in step with PluginVersion by hand
asm_text = read_text(ASSEMBLY_INFO)
for attr in ('AssemblyVersion', 'AssemblyFileVersion'):
    a = re.search(r'^\[assembly: %s\("([\d.]+)"\)\]' % attr, asm_text, re.M)
    if not a or a.group(1) != version:
        fail('%s is %s, PluginVersion is %s' % (attr, a and a.group(1), version))

if not os.path.isfile(DLL):
    fail('%s not found. Build the Release configuration first.' % DLL)
if os.path.getmtime(DLL) < os.path.getmtime(SOURCE):
    fail('the DLL is older than the source. Rebuild the Release configuration.')

dll = open(DLL, 'rb').read()

# The move pad image is embedded into the DLL. A DLL built from the Compile target alone has no
# image, and a later incremental build can reuse it.
# 操作パッドの図柄は DLL に埋め込む。Compile ターゲットだけで作った DLL には入らず、後の差分ビルドが使い回すことがある。
if b'CharaMoveUI.png' not in dll:
    fail('the move pad image is not embedded. Rebuild with --no-incremental.')

# A debug build writes the absolute path of the .pdb into the DLL, exposing the build machine's folders.
# デバッグビルドは .pdb の絶対パスを DLL に書き込み、ビルドした環境のフォルダ構成が露出する。
for pattern in (rb'[A-Za-z]:\\[\x20-\x7e]{3}', rb'[A-Za-z]\x00:\x00\\\x00[\x20-\x7e]\x00'):
    hit = re.search(pattern, dll)
    if hit:
        fail('the DLL contains an absolute path near offset %d. Build with DebugType=none.' % hit.start())

readme = read_text(os.path.join(ROOT, 'README.md'))
for link in REPO_LINKS:
    readme = readme.replace('](%s)' % link, '](%s%s)' % (REPO_URL, link))

entries = [
    ('BepInEx/plugins/CompositionDirector/Composition Director.dll', dll),
    ('README_CompositionDirector.md', readme.encode('utf-8')),
    ('LICENSE', open(os.path.join(ROOT, 'LICENSE'), 'rb').read()),
]

out_dir = os.path.join(ROOT, 'release')
os.makedirs(out_dir, exist_ok=True)
out = os.path.join(out_dir, 'CompositionDirector_v%s.zip' % version)

with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for name, data in entries:
        z.writestr(name, data)
        print('%-62s %8d  %s' % (name, len(data), hashlib.md5(data).hexdigest()[:8]))

print()
print('Composition Director v%s' % version)
print('-> %s (%.1f KB)' % (os.path.relpath(out, ROOT), os.path.getsize(out) / 1024.0))
