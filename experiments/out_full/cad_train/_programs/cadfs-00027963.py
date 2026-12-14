import sand3d as s3d

BODY_HEIGHT = 100.0
STRAIGHT_HALF_LENGTH = 36.29
OUTER_HALF_WIDTH = 9.36
CUTOUT_CENTER_Z = 54.26
CUTTER_DEPTH = 25.0

body = s3d.extrude("CapsuleBody", s3d.poly([
    s3d.arc(center=(-STRAIGHT_HALF_LENGTH, 0), r=OUTER_HALF_WIDTH, start=90, end=270),
    s3d.arc(center=(STRAIGHT_HALF_LENGTH, 0), r=OUTER_HALF_WIDTH, start=270, end=450),
]), BODY_HEIGHT)
# Source hexagon's measured X/Z offsets, rounded to 0.01 mm.
hexagon_offsets = [
    (0.11, 9.61),
    (8.38, 4.71),
    (8.27, -4.90),
    (-0.11, -9.61),
    (-8.38, -4.71),
    (-8.27, 4.90),
]
cutter = s3d.extrude("Cutout", s3d.poly(hexagon_offsets), CUTTER_DEPTH, both=True)
cutter = s3d.at(cutter, rx=90, z=CUTOUT_CENTER_Z)
s3d.cut(body, cutter)