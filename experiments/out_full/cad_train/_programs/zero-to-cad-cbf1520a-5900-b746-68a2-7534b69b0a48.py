import sand3d as s3d

CLAMP_LENGTH = 80.0
CLAMP_HEIGHT = 30.0
THICKNESS = 8.0
CORNER_RADIUS = 5.0
PIN_HOLE_DIAMETER = 6.0
OPENING_WIDTH = 20.0
OPENING_HEIGHT = 12.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_SPACING = 15.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 30.0

body = s3d.extrude("clamp", s3d.poly([(-CLAMP_LENGTH / 2, -CLAMP_HEIGHT / 2), (CLAMP_LENGTH / 2, -CLAMP_HEIGHT / 2), (CLAMP_LENGTH / 2, CLAMP_HEIGHT / 2 - CORNER_RADIUS), s3d.arc(center=(CLAMP_LENGTH / 2 - CORNER_RADIUS, CLAMP_HEIGHT / 2 - CORNER_RADIUS), r=CORNER_RADIUS, start=0, end=90), (-CLAMP_LENGTH / 2, CLAMP_HEIGHT / 2)]), THICKNESS)
s3d.hole(body, PIN_HOLE_DIAMETER)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
opening_depth = THICKNESS / 2
opening_length = opening_depth + THICKNESS
opening = s3d.box("opening", opening_length, OPENING_WIDTH, OPENING_HEIGHT)
opening = s3d.at(opening, x=-CLAMP_LENGTH / 2 + opening_depth / 2, z=-THICKNESS / 4)
s3d.cut(body, opening)