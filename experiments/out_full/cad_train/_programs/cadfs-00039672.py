import sand3d as s3d

OUTER_RADIUS = 150.0
ROOT_RADIUS = 138.0
THICKNESS = 4.0
BORE_RADIUS = 25.0
PATTERN_ANGLE = 10.0
PATTERN_COUNT = 36
ARC_SEGMENTS = 8

root = s3d.extrude("Gear", s3d.circle(ROOT_RADIUS * 2), THICKNESS)
# The tooth outline is the sketch's one repeated radial tooth profile, rounded to 0.01 mm.
TOOTH_OUTLINE = [
    (0.0, 150.0),
    (25.89, 147.75),
    (17.10, 145.56),
    (10.19, 139.61),
    (7.00, 134.85),
    (0.39, 129.58),
    (-0.40, 138.0),
]
tooth_profile = s3d.poly(TOOTH_OUTLINE)
tooth = s3d.extrude("Tooth", tooth_profile, THICKNESS)
teeth = s3d.at(tooth, on=s3d.ring(PATTERN_COUNT, 0))
s3d.join(root, teeth)
s3d.hole(root, BORE_RADIUS * 2)