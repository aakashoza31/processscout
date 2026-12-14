import sand3d as s3d

LENGTH = 31.0
HEIGHT = 20.0
CORNER_X = 4.5
CORNER_Y = 9.0
TIP_HEIGHT = 2.0
EXTRUSION_DEPTH = 17.2
EXTRUSION_OFFSET = 25.0
OPENING_WIDTH = 11.0
OPENING_HEIGHT = 8.0
OPENING_OFFSET = 8.0
OPENING_RADIUS_LEFT = 2.0
OPENING_RADIUS_RIGHT = 1.0

TIP_X = LENGTH / 2 - CORNER_X
profile = s3d.poly([
    (-LENGTH / 2, -TIP_HEIGHT / 2),
    (-LENGTH / 2, TIP_HEIGHT / 2),
    (-TIP_X, HEIGHT / 2),
    (TIP_X, HEIGHT / 2),
    (LENGTH / 2, TIP_HEIGHT / 2),
    (LENGTH / 2, -TIP_HEIGHT / 2),
    (TIP_X, -HEIGHT / 2),
    (-TIP_X, -HEIGHT / 2),
])
part = s3d.extrude("Part", profile, EXTRUSION_DEPTH)
left_opening = s3d.extrude("left opening", s3d.rect(OPENING_WIDTH, OPENING_HEIGHT, r=OPENING_RADIUS_LEFT), EXTRUSION_DEPTH)
right_opening = s3d.extrude("right opening", s3d.rect(OPENING_WIDTH, OPENING_HEIGHT, r=OPENING_RADIUS_RIGHT), EXTRUSION_DEPTH)
left_opening = s3d.at(left_opening, x=-OPENING_OFFSET, z=0)
right_opening = s3d.at(right_opening, x=OPENING_OFFSET, z=0)
s3d.cut(part, left_opening, right_opening)
part = s3d.at(part, z=0)