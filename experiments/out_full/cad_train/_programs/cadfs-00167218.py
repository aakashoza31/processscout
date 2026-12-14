import sand3d as s3d

BASE_RADIUS = 50.8
BASE_DEPTH = 254.0
AXIS_OFFSET = -6.98
OUTER_RADIUS = 307.35 - AXIS_OFFSET
MIDDLE_RADIUS = 158.12 - AXIS_OFFSET
INNER_RADIUS = 69.22 - AXIS_OFFSET
OUTER_Y0 = -38.15
OUTER_Y1 = -13.85
OUTER_THICKNESS = OUTER_Y1 - OUTER_Y0
MIDDLE_Y0 = -76.3
MIDDLE_Y1 = 76.3
INNER_Y0 = -89.0
INNER_Y1 = 89.0
SEGMENTS = 128

base = s3d.at(s3d.extrude("Base", s3d.circle(2 * BASE_RADIUS), BASE_DEPTH, both=True), x=-AXIS_OFFSET, z=OUTER_RADIUS)
outer_negative = s3d.at(s3d.extrude("OuterNegative", s3d.circle(2 * OUTER_RADIUS), OUTER_THICKNESS, both=True), x=0, y=(OUTER_Y0 + OUTER_Y1) / 2, z=OUTER_RADIUS, rx=90)
outer_positive = s3d.at(s3d.extrude("OuterPositive", s3d.circle(2 * OUTER_RADIUS), OUTER_THICKNESS, both=True), x=0, y=-(OUTER_Y0 + OUTER_Y1) / 2, z=OUTER_RADIUS, rx=90)
middle = s3d.at(s3d.extrude("Middle", s3d.circle(2 * MIDDLE_RADIUS), MIDDLE_Y1 - MIDDLE_Y0, both=True), x=0, y=(MIDDLE_Y0 + MIDDLE_Y1) / 2, z=OUTER_RADIUS, rx=90)
inner = s3d.at(s3d.extrude("Inner", s3d.circle(2 * INNER_RADIUS), INNER_Y1 - INNER_Y0, both=True), x=0, y=(INNER_Y0 + INNER_Y1) / 2, z=OUTER_RADIUS, rx=90)
result = s3d.join(base, outer_negative, outer_positive, middle, inner)