import sand3d as s3d

BASE_WIDTH = 2.0
INNER_HEIGHT = 13.0
OUTER_X = 50.0
UPPER_INNER_X = 37.0
LOWER_ARC_Y = 48.0
UPPER_ARC_Y = 50.0
EXTRUSION_DEPTH = 275.0
HOLE_RADIUS = 1.5
HOLE_OFFSET = 6.5
HOLE_1_Z = 55.0
HOLE_2_Z = 95.0
HOLE_3_Z = 235.0
CUT_DEPTH = 25.0

profile = s3d.poly([
    (0, 0),
    (BASE_WIDTH, 0),
    (BASE_WIDTH, INNER_HEIGHT),
    s3d.arc(center=(UPPER_INNER_X, INNER_HEIGHT), r=35.0, start=180, end=90),
    (OUTER_X, LOWER_ARC_Y),
    (OUTER_X, UPPER_ARC_Y),
    (UPPER_INNER_X, UPPER_ARC_Y),
    s3d.arc(center=(UPPER_INNER_X, INNER_HEIGHT), r=37.0, start=90, end=180),
])
body = s3d.extrude("Body", profile, EXTRUSION_DEPTH)
s3d.hole(body, HOLE_RADIUS * 2, depth=CUT_DEPTH, on=[s3d.Frame((0, HOLE_OFFSET, HOLE_1_Z), normal=(1, 0, 0)), s3d.Frame((0, HOLE_OFFSET, HOLE_2_Z), normal=(1, 0, 0)), s3d.Frame((0, HOLE_OFFSET, HOLE_3_Z), normal=(1, 0, 0))])
s3d.transform(body, x=-OUTER_X / 2, y=-UPPER_ARC_Y / 2)
