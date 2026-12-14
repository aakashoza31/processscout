import sand3d as s3d

RADIUS_1 = 11.86
RADIUS_2 = 11.86
RADIUS_3 = 11.06
RADIUS_4 = 11.06
# Measured section centres, shifted to the middle of the XY bounds and base z=0.
SECTION_CENTRES = [(38.57, -7.21, 16.29), (-4.47, 36.04, 13.28), (-36.69, -7.21, 14.01), (-4.47, -39.22, 10.99)]
PATH = s3d.spline(SECTION_CENTRES)

sweep = s3d.sweep("Loft", s3d.circle(RADIUS_1 + RADIUS_4), PATH)