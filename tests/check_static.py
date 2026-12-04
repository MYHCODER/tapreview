from html.parser import HTMLParser
from pathlib import Path
import json
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
class Scripts(HTMLParser):
    def __init__(self):
        super().__init__(); self.active = False; self.parts = []
    def handle_starttag(self, tag, attrs):
        if tag == 'script' and not dict(attrs).get('src'):
            self.active = True; self.parts.append('')
    def handle_endtag(self, tag):
        if tag == 'script': self.active = False
    def handle_data(self, data):
        if self.active: self.parts[-1] += data

manifest = json.loads((ROOT / 'manifest.webmanifest').read_text())
for icon in manifest.get('icons', []):
    assert (ROOT / icon['src'].lstrip('./')).is_file(), icon
with tempfile.TemporaryDirectory() as temp:
    for name in ('index.html', 'debug.html'):
        parser = Scripts(); parser.feed((ROOT / name).read_text())
        for i, source in enumerate(parser.parts):
            path = Path(temp) / f'{name}-{i}.js'; path.write_text(source)
            subprocess.run(['node', '--check', str(path)], check=True)
print('Static checks passed; browser behavior not tested.')
