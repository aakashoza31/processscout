import sand3d as s3d

OUTER_X = 200.0
OUTER_Y = 300.0
NOTCH_HALF_WIDTH = 100.0
NOTCH_LEVEL = 250.0
ARC_RADIUS = 50.0
THICKNESS = 2.0

profile = s3d.poly([
    (-OUTER_X, OUTER_Y),
    (-OUTER_X + ARC_RADIUS, OUTER_Y),
    s3d.arc(center=(-NOTCH_HALF_WIDTH, OUTER_Y), r=ARC_RADIUS, start=180, end=270),
    (NOTCH_HALF_WIDTH, NOTCH_LEVEL),
    s3d.arc(center=(NOTCH_HALF_WIDTH, OUTER_Y), r=ARC_RADIUS, start=270, end=360),
    (OUTER_X, OUTER_Y),
    (OUTER_X, -OUTER_Y),
    (OUTER_X - ARC_RADIUS, -OUTER_Y),
    s3d.arc(center=(NOTCH_HALF_WIDTH, -OUTER_Y), r=ARC_RADIUS, start=0, end=90),
    (-NOTCH_HALF_WIDTH, -NOTCH_LEVEL),
    s3d.arc(center=(-NOTCH_HALF_WIDTH, -OUTER_Y), r=ARC_RADIUS, start=90, end=180),
    (-OUTER_X, -OUTER_Y),
])
plate = s3d.extrude("ParametricPlate", profile, THICKNESS)