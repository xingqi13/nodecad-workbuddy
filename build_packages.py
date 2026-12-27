"""Rebuild both NodeCAD ZIP files from the WorkBuddy source package or its extracted directory."""
import argparse
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent
VERSION = '1.8.0'
FILES = (
    'LICENSE',
    'SKILL.md',
    'assets/icon.png',
    'building/README.md',
    'building/brief/brief.py',
    'building/brief/examples/三层-庭院.csv',
    'building/brief/examples/三层-花园.csv',
    'building/brief/examples/单层-A.csv',
    'building/brief/examples/单层-B.csv',
    'building/brief/使用说明.md',
    'building/brief/林溪改版.csv',
    'building/catalog/tool/LICENSE',
    'building/catalog/tool/README.md',
    'building/catalog/tool/catalog.py',
    'building/catalog/tool/examples/baffle-plate.json',
    'building/catalog/tool/examples/basement-plate.json',
    'building/catalog/tool/examples/bath-plate.json',
    'building/catalog/tool/examples/can-plate.json',
    'building/catalog/tool/examples/ceiling-plate.json',
    'building/catalog/tool/examples/combo-plate.json',
    'building/catalog/tool/examples/corner-plate.json',
    'building/catalog/tool/examples/curve-plate.json',
    'building/catalog/tool/examples/door-plate.json',
    'building/catalog/tool/examples/drain-plate.json',
    'building/catalog/tool/examples/eave-plate.json',
    'building/catalog/tool/examples/edge-joint.json',
    'building/catalog/tool/examples/facade-plate.json',
    'building/catalog/tool/examples/flight-plate.json',
    'building/catalog/tool/examples/green-plate.json',
    'building/catalog/tool/examples/guard-plate.json',
    'building/catalog/tool/examples/joint-plate.json',
    'building/catalog/tool/examples/kitchen-plate.json',
    'building/catalog/tool/examples/lobby-plate.json',
    'building/catalog/tool/examples/partition-plate.json',
    'building/catalog/tool/examples/pedestal-plate.json',
    'building/catalog/tool/examples/pitch-plate.json',
    'building/catalog/tool/examples/pivot-plate.json',
    'building/catalog/tool/examples/rail-plate.json',
    'building/catalog/tool/examples/ramp-plate.json',
    'building/catalog/tool/examples/roof-plate.json',
    'building/catalog/tool/examples/sleeve-plate.json',
    'building/catalog/tool/examples/stair-plate.json',
    'building/catalog/tool/examples/stone-plate.json',
    'building/catalog/tool/examples/threshold-plate.json',
    'building/catalog/tool/examples/wall-plate.json',
    'building/catalog/tool/examples/window-plate.json',
    'building/catalog/tool/max/JD-01.json',
    'building/catalog/tool/max/JD-02.json',
    'building/catalog/tool/max/JD-03.json',
    'building/catalog/tool/max/JD-04.json',
    'building/catalog/tool/max/JD-05.json',
    'building/catalog/tool/max/JD-06.json',
    'building/catalog/tool/max/JD-07.json',
    'building/catalog/tool/max/JD-08.json',
    'building/catalog/tool/max/JD-09.json',
    'building/catalog/tool/max/JD-10.json',
    'building/catalog/tool/max/JD-11.json',
    'building/catalog/tool/max/JD-12.json',
    'building/catalog/tool/max/JD-13.json',
    'building/catalog/tool/max/JD-14.json',
    'building/catalog/tool/max/JD-15.json',
    'building/catalog/tool/max/JD-16.json',
    'building/catalog/tool/max/JD-17.json',
    'building/catalog/tool/max/JD-18.json',
    'building/catalog/tool/max/JD-19.json',
    'building/catalog/tool/max/JD-20.json',
    'building/catalog/tool/max/JD-21.json',
    'building/catalog/tool/max/JD-22.json',
    'building/catalog/tool/max/JD-23.json',
    'building/catalog/tool/max/JD-24.json',
    'building/catalog/tool/max/JD-25.json',
    'building/catalog/tool/max/JD-26.json',
    'building/catalog/tool/max/JD-27.json',
    'building/catalog/tool/max/JD-28.json',
    'building/catalog/tool/max/JD-29.json',
    'building/catalog/tool/max/JD-30.json',
    'building/catalog/tool/max/JD-31.json',
    'building/catalog/tool/max/JD-32.json',
    'building/catalog/tool/min/JD-01.json',
    'building/catalog/tool/min/JD-02.json',
    'building/catalog/tool/min/JD-03.json',
    'building/catalog/tool/min/JD-04.json',
    'building/catalog/tool/min/JD-05.json',
    'building/catalog/tool/min/JD-06.json',
    'building/catalog/tool/min/JD-07.json',
    'building/catalog/tool/min/JD-08.json',
    'building/catalog/tool/min/JD-09.json',
    'building/catalog/tool/min/JD-10.json',
    'building/catalog/tool/min/JD-11.json',
    'building/catalog/tool/min/JD-12.json',
    'building/catalog/tool/min/JD-13.json',
    'building/catalog/tool/min/JD-14.json',
    'building/catalog/tool/min/JD-15.json',
    'building/catalog/tool/min/JD-16.json',
    'building/catalog/tool/min/JD-17.json',
    'building/catalog/tool/min/JD-18.json',
    'building/catalog/tool/min/JD-19.json',
    'building/catalog/tool/min/JD-20.json',
    'building/catalog/tool/min/JD-21.json',
    'building/catalog/tool/min/JD-22.json',
    'building/catalog/tool/min/JD-23.json',
    'building/catalog/tool/min/JD-24.json',
    'building/catalog/tool/min/JD-25.json',
    'building/catalog/tool/min/JD-26.json',
    'building/catalog/tool/min/JD-27.json',
    'building/catalog/tool/min/JD-28.json',
    'building/catalog/tool/min/JD-29.json',
    'building/catalog/tool/min/JD-30.json',
    'building/catalog/tool/min/JD-31.json',
    'building/catalog/tool/min/JD-32.json',
    'building/catalog/tool/requirements.txt',
    'building/catalog/tool/scripts/axon.py',
    'building/catalog/tool/scripts/baffle_plate.py',
    'building/catalog/tool/scripts/basement_plate.py',
    'building/catalog/tool/scripts/bath_plate.py',
    'building/catalog/tool/scripts/can_plate.py',
    'building/catalog/tool/scripts/ceiling_plate.py',
    'building/catalog/tool/scripts/combo_plate.py',
    'building/catalog/tool/scripts/corner_plate.py',
    'building/catalog/tool/scripts/curve_plate.py',
    'building/catalog/tool/scripts/cutviews.py',
    'building/catalog/tool/scripts/domestic.py',
    'building/catalog/tool/scripts/door_plate.py',
    'building/catalog/tool/scripts/draft.py',
    'building/catalog/tool/scripts/drain_plate.py',
    'building/catalog/tool/scripts/eave_plate.py',
    'building/catalog/tool/scripts/edge_joint.py',
    'building/catalog/tool/scripts/facade_plate.py',
    'building/catalog/tool/scripts/flight_plate.py',
    'building/catalog/tool/scripts/folds.py',
    'building/catalog/tool/scripts/glazing.py',
    'building/catalog/tool/scripts/green_plate.py',
    'building/catalog/tool/scripts/guard_plate.py',
    'building/catalog/tool/scripts/joint_plate.py',
    'building/catalog/tool/scripts/kitchen_plate.py',
    'building/catalog/tool/scripts/lobby_plate.py',
    'building/catalog/tool/scripts/materials.py',
    'building/catalog/tool/scripts/nodecad.py',
    'building/catalog/tool/scripts/partition_plate.py',
    'building/catalog/tool/scripts/pedestal_plate.py',
    'building/catalog/tool/scripts/pens.py',
    'building/catalog/tool/scripts/pitch_plate.py',
    'building/catalog/tool/scripts/pivot_plate.py',
    'building/catalog/tool/scripts/plate.py',
    'building/catalog/tool/scripts/preflight.py',
    'building/catalog/tool/scripts/rail_plate.py',
    'building/catalog/tool/scripts/ramp_plate.py',
    'building/catalog/tool/scripts/requirements.txt',
    'building/catalog/tool/scripts/roof_plate.py',
    'building/catalog/tool/scripts/sheet_catalog.py',
    'building/catalog/tool/scripts/sheets.py',
    'building/catalog/tool/scripts/sleeve_plate.py',
    'building/catalog/tool/scripts/stair_plate.py',
    'building/catalog/tool/scripts/stone_plate.py',
    'building/catalog/tool/scripts/studio.py',
    'building/catalog/tool/scripts/threshold_plate.py',
    'building/catalog/tool/scripts/wall_plate.py',
    'building/catalog/tool/scripts/window_plate.py',
    'building/catalog/tool/series.json',
    'building/details.py',
    'building/native3/plot.py',
    'building/native3/prepare_pdf.py',
    'building/office/audit3.py',
    'building/office/basementdetail.py',
    'building/office/ceil3.py',
    'building/office/courtyard.json',
    'building/office/eavedetail.py',
    'building/office/elev3.py',
    'building/office/fitout3.py',
    'building/office/garden.json',
    'building/office/handraildetail.py',
    'building/office/jambdetail.py',
    'building/office/jointdetail.py',
    'building/office/model3.py',
    'building/office/office.py',
    'building/office/parapetdetail.py',
    'building/office/pipedetail.py',
    'building/office/plans3.py',
    'building/office/plinthdetail.py',
    'building/office/sheets3.py',
    'building/office/sleevedetail.py',
    'building/office/stairdetail.py',
    'building/office/storm3.py',
    'building/office/wall3.py',
    'building/office/wetdetail.py',
    'building/office/windowdetail.py',
    'building/requirements.txt',
    'building/siteplan/draw.py',
    'building/siteplan/layout.py',
    'building/siteplan/site-A.json',
    'building/siteplan/site-B.json',
    'building/stairs/draw_stairs.py',
    'building/stairs/examples/courtyard.json',
    'building/stairs/examples/garden.json',
    'building/stairs/stair_model.py',
    'building/stairs/stairs.py',
    'building/studio/core.py',
    'building/studio/details.py',
    'building/studio/entry.py',
    'building/studio/examples/A.json',
    'building/studio/examples/B.json',
    'building/studio/issue.py',
    'building/studio/make.py',
    'building/studio/notes.py',
    'building/studio/plans.py',
    'building/studio/review.py',
    'building/studio/views.py',
    'building/wetroom/A.json',
    'building/wetroom/B.json',
    'building/wetroom/audit.py',
    'building/wetroom/details.py',
    'building/wetroom/draw.py',
    'building/wetroom/model.py',
    'building/wetroom/views.py',
    'building/work.py',
    'building/制图校核表.md',
    'building/节点大样.md',
    'examples/flashing-study-test.json',
    'examples/floor-study.json',
    'examples/parapet-test.json',
    'references/dimension-review.md',
    'references/drafting-standards.md',
    'references/envelope-details.md',
    'references/floor-revision.md',
    'references/instance-edit.md',
    'references/interior-details.md',
    'references/sheet-expression.md',
    'references/study-scope.md',
    'references/tools.md',
    'references/window-pair.md',
    'references/window-sections.md',
    'scripts/detail_redraw.py',
    'scripts/detail_refinements.py',
    'scripts/floor_section.py',
    'scripts/floor_section_dxf.py',
    'scripts/instance_edit.py',
    'scripts/legacy_dxf.py',
    'scripts/measure_floor.py',
    'scripts/measure_sill.py',
    'scripts/nodecad.py',
    'scripts/note_index.py',
    'scripts/old_note.py',
    'scripts/preflight.py',
    'scripts/requirements.txt',
    'scripts/revise_floor.py',
    'scripts/window_pair.py',
    'scripts/window_sections.py',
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
    body = body.split('\n## 交付说明\n', 1)[0].rstrip() + '\n'
    result[entry] = ('---\n' + '\n'.join(fields) + f'\nmetadata:\n  version: "{VERSION}"\n---\n' + body).encode()
    preflight = 'nodecad/scripts/preflight.py'
    script = data[preflight].decode('utf-8')
    old = 'PACKAGE = "workbuddy"'
    if script.count(old) != 1:
        raise ValueError('Unexpected preflight format')
    result[preflight] = script.replace(old, 'PACKAGE = "codex"').encode()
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
                info = ZipInfo(name, (2026, 12, 27, 22, 40, 0))
                info.create_system = 0
                archive.writestr(info, data[name], compress_type=ZIP_DEFLATED, compresslevel=6)
        with ZipFile(dest) as archive:
            if archive.testzip() or archive.namelist() != PATHS:
                raise ValueError('Invalid package')
        if dest.stat().st_size >= 3_000_000:
            raise ValueError('Package too large')
        print(dest)


if __name__ == '__main__':
    main()
