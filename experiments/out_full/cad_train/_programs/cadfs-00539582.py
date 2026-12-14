import sand3d as s3d

HALF_WIDTH = 92.5
HALF_HEIGHT = 72.5
CORNER_RADIUS = 40.0
BODY_DEPTH = 100.0
BODY_OFFSET = 25.0

body = s3d.extrude("RoundedBody", s3d.poly([
    (-52.5, HALF_HEIGHT), (52.5, HALF_HEIGHT),
    s3d.arc(center=(52.5, 32.5), r=CORNER_RADIUS, start=90, end=0),
    (HALF_WIDTH, -32.5),
    s3d.arc(center=(52.5, -32.5), r=CORNER_RADIUS, start=0, end=-90),
    (-52.5, -HALF_HEIGHT),
    s3d.arc(center=(-52.5, -32.5), r=CORNER_RADIUS, start=-90, end=-180),
    (-HALF_WIDTH, 32.5),
    s3d.arc(center=(-52.5, 32.5), r=CORNER_RADIUS, start=180, end=90),
]), BODY_DEPTH)