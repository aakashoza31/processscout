import sand3d as s3d

HALF_WIDTH = 114.3
INNER_SIDE = 101.6
HALF_HEIGHT = 50.8
SHOULDER_Y = 38.1
INNER_ARC_Y = 31.75
NOTCH_END_Y = 25.4
ARC_RADIUS = 6.35
THICKNESS = 0.254

plate = s3d.extrude("Thin_Profiled_Plate", s3d.poly([
    (-HALF_WIDTH, HALF_HEIGHT),
    (HALF_WIDTH, HALF_HEIGHT),
    (HALF_WIDTH, SHOULDER_Y),
    s3d.arc(center=(HALF_WIDTH - ARC_RADIUS, SHOULDER_Y), r=ARC_RADIUS, start=0, end=-90),
    s3d.arc(center=(INNER_SIDE, INNER_ARC_Y), r=ARC_RADIUS, start=-90, end=0),
    (INNER_SIDE, 0),
    (INNER_SIDE, -NOTCH_END_Y),
    s3d.arc(center=(INNER_SIDE, -INNER_ARC_Y), r=ARC_RADIUS, start=90, end=0),
    s3d.arc(center=(HALF_WIDTH - ARC_RADIUS, -SHOULDER_Y), r=ARC_RADIUS, start=90, end=0),
    (HALF_WIDTH, -HALF_HEIGHT),
    (-HALF_WIDTH, -HALF_HEIGHT),
    s3d.arc(center=(-HALF_WIDTH + ARC_RADIUS, -SHOULDER_Y), r=ARC_RADIUS, start=180, end=90),
    s3d.arc(center=(-INNER_SIDE, -INNER_ARC_Y), r=ARC_RADIUS, start=0, end=90),
    (-INNER_SIDE, 0),
    (-INNER_SIDE, NOTCH_END_Y),
    s3d.arc(center=(-INNER_SIDE, INNER_ARC_Y), r=ARC_RADIUS, start=0, end=-90),
    s3d.arc(center=(-HALF_WIDTH + ARC_RADIUS, SHOULDER_Y), r=ARC_RADIUS, start=-90, end=-180),
]), THICKNESS)