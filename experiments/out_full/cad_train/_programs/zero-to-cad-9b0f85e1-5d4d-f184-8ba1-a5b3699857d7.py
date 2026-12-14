import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 30.0
BRACKET_THICKNESS = 8.0
WALL_THICKNESS = 3.0
RIB_HEIGHT = 6.0
RIB_WIDTH = 12.0
HOLE_DIAMETER = 6.0
INNER_FILLET_RADIUS = 2.0
RIB_FILLET_RADIUS = 1.0
RIB_CHAMFER = 0.5

inner_length = BRACKET_LENGTH - 2 * WALL_THICKNESS
inner_width = BRACKET_WIDTH - WALL_THICKNESS
rib_extrusion = BRACKET_THICKNESS

frame = s3d.extrude("Bracket", s3d.rect(BRACKET_LENGTH, BRACKET_WIDTH), BRACKET_THICKNESS)
opening = s3d.at(s3d.extrude("Opening", s3d.rect(inner_length, inner_width), BRACKET_THICKNESS + 2 * WALL_THICKNESS), z=-WALL_THICKNESS)
s3d.cut(frame, opening)
rib = s3d.at(s3d.box("Rib", rib_extrusion, RIB_WIDTH, RIB_HEIGHT), x=-BRACKET_LENGTH / 2 - rib_extrusion / 2, z=(BRACKET_THICKNESS - RIB_HEIGHT) / 2)
s3d.join(frame, rib)