import sand3d as s3d

ARC_RADIUS = 9.0
BODY_WIDTH = 30.0
BODY_BOTTOM = -31.0
BODY_TOP = 29.0
BODY_DEPTH = 50.0
HOLE_DIAMETER = 7.9375

part = s3d.extrude("Part", s3d.poly([
    s3d.arc(center=(0, 0), r=ARC_RADIUS, start=-90, end=90),
    (0, BODY_TOP),
    (BODY_WIDTH, BODY_TOP),
    (BODY_WIDTH, BODY_BOTTOM),
    (0, BODY_BOTTOM),
]), BODY_DEPTH)
part = s3d.at(part, x=-BODY_WIDTH / 2, y=1)
# Measured through-hole centres in the part's centred x/y coordinates, rounded to 0.01 mm.
HOLE_CENTRES = [
    (BODY_WIDTH / 2, -20, 38),
    (BODY_WIDTH / 2, 19.89, 38),
    (BODY_WIDTH / 2, -20, 9.51),
    (BODY_WIDTH / 2, 19.89, 9.51),
]
hole_frames = [
    s3d.Frame(HOLE_CENTRES[0], normal=(1, 0, 0), up=(0, 0, 1)),
    s3d.Frame(HOLE_CENTRES[1], normal=(1, 0, 0), up=(0, 0, 1)),
    s3d.Frame(HOLE_CENTRES[2], normal=(1, 0, 0), up=(0, 0, 1)),
    s3d.Frame(HOLE_CENTRES[3], normal=(1, 0, 0), up=(0, 0, 1)),
]
s3d.hole(part, HOLE_DIAMETER, on=hole_frames)