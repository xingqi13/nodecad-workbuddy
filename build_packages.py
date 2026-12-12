"""Rebuild both NodeCAD ZIP files from the WorkBuddy source package or its extracted directory."""
import argparse
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent
VERSION = '1.5.2'
FILES = (
    'LICENSE', 'SKILL.md', 'assets/icon.png', 'scripts/requirements.txt',
    *('examples/' + n + '.json' for n in ('flashing-study-test', 'floor-study', 'parapet-test')),
    *('references/' + n + '.md' for n in (
        'dimension-review', 'drafting-standards', 'envelope-details', 'floor-revision',
        'instance-edit', 'interior-details', 'sheet-expression', 'study-scope', 'tools',
        'window-pair', 'window-sections')),
    *('scripts/' + n + '.py' for n in (
        'detail_redraw', 'detail_refinements', 'floor_section', 'floor_section_dxf',
        'instance_edit', 'legacy_dxf', 'measure_floor', 'measure_sill', 'nodecad',
        'note_index', 'old_note', 'preflight', 'revise_floor', 'window_pair', 'window_sections')),
)
PATHS = sorted('nodecad/' + s for s in FILES)


def sources(folder):
    if folder is None:
        with ZipFile(ROOT / 'nodecad-workbuddy.zip') as z:
            if sorted(z.namelist()) != PATHS or z.testzip():
                raise ValueError('Invalid WorkBuddy source package')
            return {k: z.read(k) for k in PATHS}
    src = folder.resolve(strict=True)
    result = {}
    for name in PATHS:
        path = (src / name.removeprefix('nodecad/')).resolve(strict=True)
        if not path.is_relative_to(src):
            raise ValueError('Source outside the skill directory')
        result[name] = path.read_bytes()
    return result


def codex_variant(data):
    """Use Codex metadata.version and let the packaged preflight read that exact field."""
    result = data.copy()
    entry = 'nodecad/SKILL.md'
    start, header, body = data[entry].decode('utf-8').split('---\n', 2)
    if start or f'version: {VERSION}' not in header.splitlines():
        raise ValueError('Unexpected skill version')
    fields = [s for s in header.splitlines() if s.startswith(('name: ', 'description: '))]
    if len(fields) != 2 or fields[0] != 'name: nodecad':
        raise ValueError('Unexpected skill header')
    result[entry] = ('---\n' + '\n'.join(fields) + f'\nmetadata:\n  version: "{VERSION}"\n---\n' + body).encode()
    preflight = 'nodecad/scripts/preflight.py'
    script = data[preflight].decode('utf-8')
    old = 'header = rows[1:rows.index("---", 1)]'
    if script.count(old) != 1:
        raise ValueError('Unexpected preflight format')
    new = old + """
                if len(header) != 4 or header[-2:] != ["metadata:", f'  version: "{VERSION}"']:
                    errors.append("SKILL.md metadata.version 与当前版本不一致")
                else:
                    header = header[:-2] + ["version: " + VERSION]"""
    result[preflight] = script.replace(old, new).encode()
    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--source', type=Path, help='Extracted WorkBuddy nodecad directory')
    ap.add_argument('--out', type=Path, default=ROOT / 'dist', help='New output directory')
    args = ap.parse_args()
    wb = sources(args.source)
    codex = codex_variant(wb)
    args.out.mkdir(parents=True, exist_ok=False)
    for target, data in [('workbuddy', wb), ('codex', codex)]:
        dest = args.out / f'nodecad-{target}.zip'
        with ZipFile(dest, 'x') as archive:
            for name in PATHS:
                archive.writestr(ZipInfo(name, (2026, 12, 12, 0, 0, 0)), data[name], compress_type=ZIP_DEFLATED)
        with ZipFile(dest) as archive:
            if archive.testzip() or archive.namelist() != PATHS:
                raise ValueError('Invalid package')
        print(dest)


if __name__ == '__main__':
    main()
