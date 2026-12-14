import sand3d as s3d

OUTER_RADIUS = 8.0
BODY_HEIGHT = 10.0
BODY_LENGTH = 40.0
TOP_FILLET = 0.5
HOLE_RADIUS = 1.25
HOLE_DEPTH = 4.1
HOLE_OFFSET_FROM_END = 5.0

body = s3d.extrude("ParametricBody", s3d.poly([
    (-OUTER_RADIUS + TOP_FILLET, BODY_HEIGHT),
    (OUTER_RADIUS - TOP_FILLET, BODY_HEIGHT),
    s3d.arc(center=(OUTER_RADIUS - TOP_FILLET, BODY_HEIGHT - TOP_FILLET), r=TOP_FILLET, start=90, end=0),
    (OUTER_RADIUS, BODY_HEIGHT - TOP_FILLET),
    s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=0, end=-180),
    (-OUTER_RADIUS, BODY_HEIGHT - TOP_FILLET),
    s3d.arc(center=(-OUTER_RADIUS + TOP_FILLET, BODY_HEIGHT - TOP_FILLET), r=TOP_FILLET, start=180, end=90),
]), BODY_LENGTH, both=True)
body = s3d.at(body, rx=90, z=OUTER_RADIUS)
hole_frames = s3d.grid(2, 1, BODY_LENGTH - 2 * HOLE_OFFSET_FROM_END, on=s3d.Frame((0, 0, BODY_HEIGHT + OUTER_RADIUS)).turn(rz=90))
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=hole_frames)