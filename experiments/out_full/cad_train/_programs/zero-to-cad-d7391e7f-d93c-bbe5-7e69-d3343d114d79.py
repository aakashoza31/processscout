import sand3d as s3d

CLAMP_LENGTH = 80.0
CLAMP_WIDTH = 40.0
CLAMP_THICKNESS = 12.0
WALL_THICKNESS = 5.0
WEB_THICKNESS = 8.0
FILLET_RADIUS = 3.0
HOLE_DIAMETER = 6.0
HOLE_SPACING_X = 20.0

opening_width = (CLAMP_WIDTH - WEB_THICKNESS) / 2 - WALL_THICKNESS
opening_length = CLAMP_LENGTH - 2 * WALL_THICKNESS

clamp = s3d.box("Clamp", CLAMP_LENGTH, CLAMP_WIDTH, CLAMP_THICKNESS)
s3d.cut(clamp,
    s3d.at(s3d.box("Left opening", opening_length, opening_width, CLAMP_THICKNESS + 2), y=-(WEB_THICKNESS / 2 + opening_width / 2), z=-1),
    s3d.at(s3d.box("Right opening", opening_length, opening_width, CLAMP_THICKNESS + 2), y=WEB_THICKNESS / 2 + opening_width / 2, z=-1))
web = s3d.box("Web", opening_length, WEB_THICKNESS, CLAMP_THICKNESS)
s3d.fillet(web, FILLET_RADIUS, edges="all")
s3d.join(clamp, web)