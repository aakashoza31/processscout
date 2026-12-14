import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
BASE_THICKNESS = 10.0
D_BORE_DIAMETER = 20.0
D_FLAT_OFFSET = 5.0
POCKET_WIDTH = 15.0
POCKET_HEIGHT = 12.0
POCKET_DEPTH = 8.0
HOLE_DIAMETER = 5.0
HOLE_MARGIN = 8.0
HOLE_ROWS = 2
HOLE_COLS = 3

part = s3d.box("Part", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.hole(part, D_BORE_DIAMETER)
flat_cut_offset = D_BORE_DIAMETER / 2 + D_FLAT_OFFSET
flat = s3d.at(s3d.extrude("flat", s3d.rect(D_BORE_DIAMETER, BASE_THICKNESS * 2), BASE_THICKNESS + 4, both=True), x=flat_cut_offset, z=BASE_THICKNESS / 2)
s3d.cut(part, flat)
pocket = s3d.at(s3d.extrude("side pocket", s3d.rect(POCKET_DEPTH + 2, POCKET_WIDTH), POCKET_HEIGHT, both=True), x=BASE_LENGTH / 2 - POCKET_DEPTH / 2 + 1, z=BASE_THICKNESS / 2)
s3d.cut(part, pocket)
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, (BASE_LENGTH - 2 * HOLE_MARGIN) / (HOLE_COLS - 1), (BASE_WIDTH - 2 * HOLE_MARGIN) / (HOLE_ROWS - 1)))