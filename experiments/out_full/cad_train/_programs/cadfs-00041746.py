import sand3d as s3d

HALF_WIDTH = 28.64
BOTTOM_Y = -44.93
TOP_Y = 44.93
FILLET_START_X = -15.94
FILLET_END_Y = 32.23
FILLET_RADIUS = 12.7
DEPTH = 76.2
TOP_HOLE_X = -13.25
TOP_HOLE_Y = -18.16
TOP_HOLE_RADIUS = 8.44
TOP_HOLE_DEPTH = 25.4
SIDE_HOLE_Y = 7.46
SIDE_HOLE_Z = 40.5
SIDE_HOLE_RADIUS = 13.91

block = s3d.extrude("RoundedBlock", s3d.poly([
    (-HALF_WIDTH, BOTTOM_Y), (HALF_WIDTH, BOTTOM_Y),
    (HALF_WIDTH, TOP_Y), (FILLET_START_X, TOP_Y),
    s3d.arc(center=(FILLET_START_X, FILLET_END_Y), r=FILLET_RADIUS, start=90, end=180),
    (-HALF_WIDTH, BOTTOM_Y),
]), DEPTH)
s3d.hole(block, 2 * TOP_HOLE_RADIUS, depth=TOP_HOLE_DEPTH, on=(TOP_HOLE_X, TOP_HOLE_Y))
side_frame = s3d.Frame(origin=(-HALF_WIDTH, SIDE_HOLE_Y, SIDE_HOLE_Z), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(block, 2 * SIDE_HOLE_RADIUS, on=side_frame)