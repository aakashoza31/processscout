import sand3d as s3d

BRACKET_LENGTH = 70.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 8.0
LEG_CUT_WIDTH = 30.0
LEG_CUT_HEIGHT = 20.0
RIB_WIDTH = 20.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 12.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 6.0
HOLE_SPACING = 12.0
HOLE_OFFSET_X = 8.0
CHAMFER_DISTANCE = 1.5

inner_length = BRACKET_LENGTH - LEG_CUT_WIDTH
inner_width = BRACKET_WIDTH - LEG_CUT_HEIGHT
rib_x_offset = -BRACKET_LENGTH / 2 + RIB_WIDTH / 2 + 6.0
hole_x = -BRACKET_LENGTH / 2 + HOLE_OFFSET_X
base = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
opening = s3d.at(s3d.box("opening", inner_length, inner_width, BRACKET_THICKNESS * 2), z=-BRACKET_THICKNESS / 2)
s3d.cut(base, opening)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), x=rib_x_offset, z=BRACKET_THICKNESS)
s3d.join(base, rib)
frames = s3d.grid(1, 4, 0, HOLE_SPACING).move(x=hole_x, y=-BRACKET_WIDTH / 2 + HOLE_SPACING)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=frames.move(z=BRACKET_THICKNESS + RIB_HEIGHT - HOLE_DEPTH))
s3d.chamfer(base, CHAMFER_DISTANCE, angle=1.0)