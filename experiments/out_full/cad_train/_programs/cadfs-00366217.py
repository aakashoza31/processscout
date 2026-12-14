import sand3d as s3d

THICKNESS = 7.112
HOLE_DIAMETER = 8.57
HOLE_CENTER_Y = 72.89

# Dallas star outline vertices in millimetres, translated to its bounding-box centre.
star = s3d.extrude("Star", s3d.poly([
    (0.0, -51.12),
    (-62.93, -96.84),
    (-38.89, -22.86),
    (-101.82, 22.86),
    (-24.04, 22.86),
    (0.0, 96.84),
    (24.04, 22.86),
    (101.82, 22.86),
    (38.89, -22.86),
    (62.93, -96.84),
]), 2 * THICKNESS)
s3d.hole(star, HOLE_DIAMETER, on=(0.0, HOLE_CENTER_Y))