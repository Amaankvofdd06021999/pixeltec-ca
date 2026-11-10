"""Create a portable source ZIP with all website assets and original vectors."""

from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parents[1]
out = root / 'exports' / 'Pixeltec-Complete-Website.zip'
out.parent.mkdir(exist_ok=True)
files = []
for folder in ('dist', 'src', 'artwork'):
    files.extend(
        p
        for p in (root / folder).rglob('*')
        if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc'
    )
files.extend([root / 'README.md', root / 'page-manifest.json', root / 'docs/ANIMATION-GUIDE.md'])
with ZipFile(out, 'w', ZIP_DEFLATED) as z:
    for p in sorted(files):
        z.write(p, 'Pixeltec/' + str(p.relative_to(root)))
with ZipFile(out) as z:
    assert z.testzip() is None
    names = z.namelist()
    for f in (
        'dist/index.html',
        'dist/motion.js',
        'dist/motion.css',
        'src/build.py',
        'src/illustrations.py',
        'artwork/mascot-animated.svg',
        'docs/ANIMATION-GUIDE.md',
    ):
        assert 'Pixeltec/' + f in names, f
    assert not any('/.git/' in n or '/.openai/' in n or '__pycache__' in n for n in names)
    print(str(out))
    print(len(names), 'files;', out.stat().st_size, 'bytes; ZIP integrity passed')
