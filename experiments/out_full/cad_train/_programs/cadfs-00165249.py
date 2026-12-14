import sand3d as s3d

STRAIGHT_LENGTH = 152.4
INNER_WIDTH = 30.6578
WALL_THICKNESS = 2.3
DEPTH = 9.525

INNER_RADIUS = INNER_WIDTH / 2
CENTER_X = INNER_RADIUS
OUTER_RADIUS = INNER_RADIUS + WALL_THICKNESS
OUTER_LEFT = CENTER_X - OUTER_RADIUS
OUTER_RIGHT = CENTER_X + OUTER_RADIUS
INNER_LEFT = CENTER_X - INNER_RADIUS
INNER_RIGHT = CENTER_X + INNER_RADIUS

outer_profile = s3d.poly([
    s3d.arc(center=(CENTER_X, 0), r=OUTER_RADIUS, start=180, end=360),
    (OUTER_RIGHT, STRAIGHT_LENGTH),
    s3d.arc(center=(CENTER_X, STRAIGHT_LENGTH), r=OUTER_RADIUS, start=0, end=180),
    (OUTER_LEFT, 0),
])
inner_profile = s3d.poly([
    s3d.arc(center=(CENTER_X, 0), r=INNER_RADIUS, start=180, end=360),
    (INNER_RIGHT, STRAIGHT_LENGTH),
    s3d.arc(center=(CENTER_X, STRAIGHT_LENGTH), r=INNER_RADIUS, start=0, end=180),
    (INNER_LEFT, 0),
])
ring = s3d.extrude("CapsuleRing", outer_profile, DEPTH)
opening = s3d.extrude("Opening", inner_profile, DEPTH)
s3d.cut(ring, opening)
s3d.transform(ring, x=-CENTER_X, y=-STRAIGHT_LENGTH / 2)