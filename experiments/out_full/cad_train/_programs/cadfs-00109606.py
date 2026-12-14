import sand3d as s3d

HALF_WIDTH = 12.7
PLATE_DEPTH = 2.0
CAP_RADIUS = 0.25

plate = s3d.extrude("ParametricPlate", s3d.poly([
    (-HALF_WIDTH, -HALF_WIDTH),
    (-7.95, -HALF_WIDTH),
    s3d.arc(center=(-7.7, -HALF_WIDTH), r=CAP_RADIUS, start=180, end=360),
    (2.31, -HALF_WIDTH),
    s3d.arc(center=(2.56, -HALF_WIDTH), r=CAP_RADIUS, start=180, end=360),
    (HALF_WIDTH, -HALF_WIDTH),
    (HALF_WIDTH, HALF_WIDTH),
    (2.81, HALF_WIDTH),
    s3d.arc(center=(2.56, HALF_WIDTH), r=CAP_RADIUS, start=0, end=180),
    (-7.45, HALF_WIDTH),
    s3d.arc(center=(-7.7, HALF_WIDTH), r=CAP_RADIUS, start=0, end=180),
    (-HALF_WIDTH, HALF_WIDTH),
]), PLATE_DEPTH)