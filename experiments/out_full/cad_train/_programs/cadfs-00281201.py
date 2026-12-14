import sand3d as s3d

LENGTH = 80.0
WIDTH = 10.0
DEPTH = 10.0
NOTCH_OUTER_X = 1.5
NOTCH_INNER_X = 0.924
NOTCH_INNER_Y = -3.62
ARC_CENTER_Y = -4.0
ARC_RADIUS = 1.0

profile = s3d.poly([
    (-LENGTH / 2, WIDTH / 2),
    (LENGTH / 2, WIDTH / 2),
    (LENGTH / 2, -WIDTH / 2),
    (NOTCH_OUTER_X, -WIDTH / 2),
    (NOTCH_INNER_X, NOTCH_INNER_Y),
    s3d.arc(center=(0, ARC_CENTER_Y), r=ARC_RADIUS, start=22.5, end=157.5),
    (-NOTCH_OUTER_X, -WIDTH / 2),
])
bar = s3d.extrude("ParametricNotchedBar", profile, DEPTH)