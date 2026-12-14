import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 8.0
BRACKET_LENGTH = 25.0
BRACKET_WIDTH = 20.0
BRACKET_HEIGHT = 12.0
HOLE_DIAMETER = 5.0
CHAMFER_SIZE = 1.0


def bracket(x, y):
    part = s3d.at(s3d.box("bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_HEIGHT), x=x, y=y, z=PLATE_THICKNESS)
    s3d.hole(part, HOLE_DIAMETER, depth=BRACKET_HEIGHT + PLATE_THICKNESS / 10, on=(x, y))
    s3d.chamfer(part, CHAMFER_SIZE, angle=1)
    return part

base = s3d.box("base_plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, PLATE_LENGTH, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, rib)
for x in (-1, 1):
    for y in (-1, 1):
        part = bracket(x * (PLATE_LENGTH / 2 - BRACKET_LENGTH / 2), y * (PLATE_WIDTH / 2 - BRACKET_WIDTH / 2))
        s3d.join(base, part)