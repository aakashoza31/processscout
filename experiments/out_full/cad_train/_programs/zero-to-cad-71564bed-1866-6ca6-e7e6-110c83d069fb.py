import sand3d as s3d

BASE_LEN = 80.0
BASE_WIDTH = 80.0
BASE_THICK = 5.0
CORNER_RADIUS = 2.0
FRAME_LEN = 70.0
FRAME_WIDTH = 70.0
FRAME_HEIGHT = 8.0
FRAME_THICKNESS = 5.0
FRAME_CORNER_RADIUS = 3.0
CHAMFER_DIST = 0.5
HOLE_RADIUS = 2.5
HOLE_SPACING = 30.0
GRID_COUNT = 3

base = s3d.extrude("base", s3d.rect(BASE_LEN, BASE_WIDTH, r=CORNER_RADIUS), BASE_THICK)
frame_outer = s3d.extrude("frame_outer", s3d.rect(FRAME_LEN, FRAME_WIDTH, r=FRAME_CORNER_RADIUS), FRAME_HEIGHT, on=base.face("top"))
s3d.join(base, frame_outer)
inner_len = FRAME_LEN - 2 * FRAME_THICKNESS
inner_width = FRAME_WIDTH - 2 * FRAME_THICKNESS
inner_profile = s3d.poly([
    (-inner_len / 2 + CHAMFER_DIST, -inner_width / 2),
    ( inner_len / 2 - CHAMFER_DIST, -inner_width / 2),
    ( inner_len / 2, -inner_width / 2 + CHAMFER_DIST),
    ( inner_len / 2, inner_width / 2 - CHAMFER_DIST),
    ( inner_len / 2 - CHAMFER_DIST, inner_width / 2),
    (-inner_len / 2 + CHAMFER_DIST, inner_width / 2),
    (-inner_len / 2, inner_width / 2 - CHAMFER_DIST),
    (-inner_len / 2, -inner_width / 2 + CHAMFER_DIST),
])
recess = s3d.at(s3d.extrude("inner_recess", inner_profile, FRAME_HEIGHT + BASE_THICK), z=BASE_THICK)
s3d.cut(base, recess)
s3d.hole(base, 2 * HOLE_RADIUS, on=s3d.grid(GRID_COUNT, GRID_COUNT, HOLE_SPACING, HOLE_SPACING))