# SPDX-License-Identifier: AGPL-3.0-or-later
import re
from pathlib import Path
from urllib.parse import unquote

# The first six are required in every GoreeCloud product repository.
required = ['docs/CHANGELOGS.md', 'docs/IMPLEMENTED FEATURES.md', 'docs/PLANNED FEATURES.md', 'docs/ROADMAP.md', 'docs/COMPETITIVE-OBJECTIVES.md', 'docs/INTEGRATIONS.md',
            'README.md', 'LICENSE', 'docs/ARCHITECTURE.md', 'docs/IMPORTS.md', 'docs/THREAT-MODEL.md', 'AGENTS.md', 'SECURITY.md', 'CONTRIBUTING.md', 'THIRD-PARTY-NOTICES.md']
for name in required:
    p = Path(name)
    assert p.is_file() and p.stat().st_size > 100, name
for p in [*Path('.').glob('*.md'), *Path('docs').glob('*.md')]:
    text = p.read_text(encoding='utf-8')
    assert 'Internal document revision:' in text and 'Last edited:' in text, p
    for link in re.findall(r'\]\(([^)#\s]+)[^)]*\)', text):
        assert re.match(r'https?://|mailto:', link) or (p.parent / unquote(link)).exists(), f'{p}: {link} does not exist'
assert 'GNU AFFERO GENERAL PUBLIC LICENSE' in Path('LICENSE').read_text()
assert 'AGPL-3.0-or-later' in Path('README.md').read_text()
for p in Path('engine').glob('*.codi'):
    assert p.read_text(encoding='utf-8').startswith('// SPDX-License-Identifier: AGPL-3.0-or-later'), p
# The page must not promise more than there is.
assert 'no server, no app, no release' in Path('README.md').read_text()
print('documents, links and licenses verified')
