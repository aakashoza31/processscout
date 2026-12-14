import sand3d as s3d

HALF_WIDTH = 20
NOTCH_RADIUS = 8
EXTRUSION_DEPTH = 600

profile = s3d.poly([
    (-HALF_WIDTH, -HALF_WIDTH),
    (-NOTCH_RADIUS, -HALF_WIDTH),
    s3d.arc(center=(0, -HALF_WIDTH), r=NOTCH_RADIUS, start=180, end=0),
    (HALF_WIDTH, -HALF_WIDTH),
    (HALF_WIDTH, -NOTCH_RADIUS),
    s3d.arc(center=(HALF_WIDTH, 0), r=NOTCH_RADIUS, start=-90, end=90),
    (HALF_WIDTH, HALF_WIDTH),
    (NOTCH_RADIUS, HALF_WIDTH),
    s3d.arc(center=(0, HALF_WIDTH), r=NOTCH_RADIUS, start=0, end=-180),
    (-HALF_WIDTH, HALF_WIDTH),
    (-HALF_WIDTH, NOTCH_RADIUS),
    s3d.arc(center=(-HALF_WIDTH, 0), r=NOTCH_RADIUS, start=90, end=270),
])
shape = s3d.extrude("ExtrudedSketch", profile, EXTRUSION_DEPTH)