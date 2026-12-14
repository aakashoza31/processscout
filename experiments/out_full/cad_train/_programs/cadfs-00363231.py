import sand3d as s3d

HALF_TOP_WIDTH = 30
TOP_END_Y = 45.84
TOP_ARC_MID_Y = 71.7
HALF_BOTTOM_WIDTH = 35
BOTTOM_END_Y = 12.3
BOTTOM_ARC_MID_Y = -28.3
THICKNESS = 15
POCKET_X = 0
POCKET_Y = 7.08
POCKET_RADIUS = 15
POCKET_DEPTH = 5
HOLE_OFFSET_X = 20
HOLE_Y = 46.7
HOLE_RADIUS = 2
HOLE_DEPTH = 5

outline = s3d.poly([
    (-HALF_TOP_WIDTH, TOP_END_Y),
    s3d.arc(through=(0, TOP_ARC_MID_Y), to=(HALF_TOP_WIDTH, TOP_END_Y)),
    (HALF_BOTTOM_WIDTH, BOTTOM_END_Y),
    s3d.arc(through=(0, BOTTOM_ARC_MID_Y), to=(-HALF_BOTTOM_WIDTH, BOTTOM_END_Y)),
])
part = s3d.extrude("Part", outline, THICKNESS)
s3d.pocket(part, s3d.circle(2 * POCKET_RADIUS), depth=POCKET_DEPTH, on=s3d.Frame((POCKET_X, POCKET_Y, THICKNESS)))
s3d.pocket(part, s3d.circle(2 * HOLE_RADIUS), depth=HOLE_DEPTH, on=s3d.grid(2, 1, 2 * HOLE_OFFSET_X).move(y=HOLE_Y).offset(THICKNESS))