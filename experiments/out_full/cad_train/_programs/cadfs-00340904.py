import sand3d as s3d

THICKNESS = 3.0
HOLE_DIAMETER = 3.0
# Bounding-box-centred sketch control points and hole centres, in millimetres.
SKETCH_POINTS = [
    (-4.66, -15.52), (1.68, -31.51), (4.63, -11.84),
    (11.18, 29.11), (1.48, 31.56), (-5.84, 2.54),
    (6.03, -29.66), (6.03, 30.34),
]
BOTTOM_LEFT, BOTTOM_MID, BOTTOM_RIGHT, TOP_RIGHT, TOP_MID, TOP_LEFT, LOWER_HOLE, UPPER_HOLE = SKETCH_POINTS

profile = s3d.poly([
    BOTTOM_LEFT,
    s3d.arc(through=BOTTOM_MID, to=BOTTOM_RIGHT),
    TOP_RIGHT,
    s3d.arc(through=TOP_MID, to=TOP_LEFT),
])
part = s3d.extrude("ParametricHandle", profile, THICKNESS)
s3d.hole(part, HOLE_DIAMETER, on=LOWER_HOLE)
s3d.hole(part, HOLE_DIAMETER, on=UPPER_HOLE)