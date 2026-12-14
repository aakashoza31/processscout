import sand3d as s3d

BRACKET_LENGTH = 70.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 8.0
CIRCLE_RADIUS = 6.0
CIRCLE_OFFSET = 10.0
RIB_WIDTH = 30.0
RIB_THICKNESS = 6.0
RIB_HEIGHT = 12.0

base_plate = s3d.box("base_plate", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
circle_protrusion = s3d.at(s3d.cylinder("circle_protrusion", 2 * CIRCLE_RADIUS, BRACKET_THICKNESS), x=BRACKET_LENGTH / 2 - CIRCLE_OFFSET)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), z=BRACKET_THICKNESS)
s3d.join(base_plate, circle_protrusion, rib)