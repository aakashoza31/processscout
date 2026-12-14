import sand3d as s3d

BRACKET_LENGTH = 70.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 10.0
BOSS_DIAMETER = 20.0
SET_SCREW_HOLE_DIAMETER = 4.0
INNER_FILLET_RADIUS = 1.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
SLOT_DEPTH = 4.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0

base = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
s3d.hole(base, SET_SCREW_HOLE_DIAMETER)
slot_y = BRACKET_WIDTH / 2 - SLOT_WIDTH / 2
slot_tool = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), SLOT_DEPTH + INNER_FILLET_RADIUS / 10)
slot_tool = s3d.at(slot_tool, y=slot_y, z=BRACKET_THICKNESS - SLOT_DEPTH + INNER_FILLET_RADIUS / 20)
slot_other = s3d.at(s3d.copy(slot_tool), y=-slot_y)
s3d.cut(base, slot_tool, slot_other)
s3d.chamfer(base, INNER_FILLET_RADIUS, angle=30)
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(3, 1, RIB_SPACING), z=BRACKET_THICKNESS - INNER_FILLET_RADIUS / 10)
s3d.join(base, ribs)