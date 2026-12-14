import sand3d as s3d

HALF_WIDTH = 25.62
STRAIGHT_HALF_LENGTH = 65.62
HOLE_RADIUS = 13.31
EXTRUSION_DEPTH = 50.8

profile = s3d.poly([
    (-HALF_WIDTH, -STRAIGHT_HALF_LENGTH),
    (HALF_WIDTH, -STRAIGHT_HALF_LENGTH),
    (HALF_WIDTH, STRAIGHT_HALF_LENGTH),
    s3d.arc(center=(0, STRAIGHT_HALF_LENGTH), r=HALF_WIDTH, start=0, end=180),
    (-HALF_WIDTH, -STRAIGHT_HALF_LENGTH),
])
body = s3d.extrude("ParametricSolid", profile, EXTRUSION_DEPTH, both=True)
s3d.hole(body, HOLE_RADIUS * 2, on=(0, STRAIGHT_HALF_LENGTH))