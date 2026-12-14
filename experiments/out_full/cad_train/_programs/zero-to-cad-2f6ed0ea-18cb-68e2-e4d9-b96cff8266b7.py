import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 50.0
BRACKET_THICKNESS = 10.0
HOLE_DIAMETER = 20.0
SLOT_WIDTH = 5.0
SLOT_SPACING_X = 15.0
FILLET_RADIUS = 2.0
MARGIN = 5.0

plate = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="side")
slots = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, BRACKET_WIDTH - 2 * MARGIN), BRACKET_THICKNESS * 2)
s3d.cut(plate, s3d.at(slots, on=s3d.grid(5, 1, SLOT_SPACING_X).move(x=-MARGIN / 2)))
s3d.hole(plate, HOLE_DIAMETER)