import sand3d as s3d
OUTER_MIN = -82.55
OUTER_MAX = 6.35
INNER_MIN = -76.2
INNER_MAX = 0.0
END_COORD = -20.574
BAR_WIDTH = 6.35
DEPTH = 25.4
HOLE_RADIUS = 5.08
HOLE_OFFSET = 29.464
HOLE_CUT_LENGTH = 12.7

profile = s3d.poly([
    (OUTER_MIN, OUTER_MAX),
    (END_COORD, OUTER_MAX),
    (END_COORD, INNER_MAX),
    (INNER_MIN, INNER_MAX),
    (INNER_MIN, INNER_MIN),
    (INNER_MAX, INNER_MIN),
    (INNER_MAX, END_COORD),
    (OUTER_MAX, END_COORD),
    (OUTER_MAX, OUTER_MIN),
    (OUTER_MIN, OUTER_MIN),
])
body = s3d.extrude("Frame", profile, DEPTH, on=s3d.Frame((0, 0, DEPTH)))
s3d.hole(body, HOLE_RADIUS * 2, depth=HOLE_CUT_LENGTH,
         on=s3d.Frame((-HOLE_OFFSET, BAR_WIDTH / 2, DEPTH + DEPTH / 2), normal=(0, 1, 0)))
s3d.hole(body, HOLE_RADIUS * 2, depth=HOLE_CUT_LENGTH,
         on=s3d.Frame((BAR_WIDTH / 2, -HOLE_OFFSET, DEPTH + DEPTH / 2), normal=(1, 0, 0)))
# Centre the source's XY bounding box and place its base at zero.
s3d.transform(body, x=38.1, y=38.1, z=-DEPTH)
