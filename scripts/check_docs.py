from pathlib import Path
required=['README.md','LICENSE','docs/ROADMAP.md','docs/FEATURES.md','docs/OBJECTIVES.md','docs/ARCHITECTURE.md','docs/IMPORTS.md','AGENTS.md','SECURITY.md','CHANGELOG.md','CONTRIBUTING.md','THIRD-PARTY-NOTICES.md']
for name in required:
    p=Path(name)
    assert p.is_file() and p.stat().st_size>100, name
    text=p.read_text(encoding='utf-8')
    if name.endswith('.md'):
        assert 'Internal document revision:' in text and 'Last edited:' in text, name
assert 'GNU AFFERO GENERAL PUBLIC LICENSE' in Path('LICENSE').read_text()
assert 'AGPL-3.0-or-later' in Path('README.md').read_text()
assert 'documentation-only' in Path('README.md').read_text()
assert 'Implemented: none' in Path('docs/FEATURES.md').read_text()
print('documentation and license baseline verified')
