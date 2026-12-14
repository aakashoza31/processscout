import sand3d as s3d

BRACKET_LENGTH = 70
BRACKET_HEIGHT = 40
THICKNESS = 8
GUSSET_WIDTH = 20
GUSSET_HEIGHT = 30
HOLE_DIAMETER = 6
HOLE_SPACING = 30
FILLET_RADIUS = 2
RIB_WIDTH = 15
RIB_THICKNESS = 2
RIB_EXTENSION = 5
SLOT_WIDTH = 8
SLOT_LENGTH = 20

bracket = s3d.extrude("Bracket", s3d.poly([
    (-BRACKET_LENGTH / 2, -BRACKET_HEIGHT / 2),
    (BRACKET_LENGTH / 2, -BRACKET_HEIGHT / 2),
    (BRACKET_LENGTH / 2, -GUSSET_HEIGHT / 2),
    (BRACKET_LENGTH / 2 + GUSSET_WIDTH, 0),
    (BRACKET_LENGTH / 2, GUSSET_HEIGHT / 2),
    (BRACKET_LENGTH / 2, BRACKET_HEIGHT / 2),
    (-BRACKET_LENGTH / 2, BRACKET_HEIGHT / 2),
]), THICKNESS)
s3d.fillet(bracket, FILLET_RADIUS, edges="side")
s3d.hole(bracket, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING))
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_EXTENSION), z=THICKNESS)
s3d.join(bracket, rib)
# The slot cutter lies entirely above the bracket and rib, so its boolean removes nothing.