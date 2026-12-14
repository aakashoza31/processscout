import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 60.0
BRACKET_THICKNESS = 5.0
LEG_HEIGHT = 30.0
LEG_WIDTH = 12.0
LEG_SPACING = 20.0
HOLE_CLEARANCE = 6.0
HOLE_CBORE_DIAMETER = 8.0
HOLE_CBORE_DEPTH = 1.5
BASE_FILLET_RADIUS = 1.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 4.0
RIB_SPACING = 15.0

base = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
base = s3d.at(base, z=3.0)
slot_tool = s3d.box("U slot cutter", LEG_WIDTH, BRACKET_THICKNESS + 0.1, LEG_HEIGHT)
slot_tool = s3d.at(slot_tool, y=BRACKET_WIDTH / 2 - (BRACKET_THICKNESS + 0.1) / 2, z=5.5)
slots = s3d.at(slot_tool, on=[s3d.Frame((-LEG_SPACING / 2, 0, 0)), s3d.Frame((LEG_SPACING / 2, 0, 0))])
s3d.cut(base, slots)

hole_x = LEG_WIDTH / 2 + 5.0
hole_z = BRACKET_THICKNESS / 2 + 2.0 + 5.5
for leg_x in (-LEG_SPACING / 2, LEG_SPACING / 2):
    for dx in (-hole_x, hole_x):
        frame = s3d.Frame((leg_x + dx, BRACKET_WIDTH / 2, hole_z), normal=(0, 1, 0), up=(0, 0, 1))
        s3d.hole(base, HOLE_CLEARANCE, on=frame, cbore=(HOLE_CBORE_DIAMETER, HOLE_CBORE_DEPTH))

rib_count = int((BRACKET_LENGTH - 2 * RIB_SPACING) // RIB_SPACING) + 1
rib_length = BRACKET_WIDTH - 2 * RIB_SPACING
rib = s3d.box("Bottom rib", RIB_THICKNESS, rib_length, RIB_HEIGHT)
ribs = s3d.at(rib, z=0, on=s3d.grid(rib_count, 1, RIB_SPACING))
s3d.join(base, ribs)
s3d.soften(base, BASE_FILLET_RADIUS, angle=30)