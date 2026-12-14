import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 30.0
BRACKET_THICKNESS = 6.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 70.0
HOLE_DIA = 4.0
MOUNTING_RADIUS = 10.0
MOUNTING_HEIGHT = 12.0
CHAMFER_DIST = 0.8
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
RIB_SPACING = 20.0

body = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
s3d.hole(body, 2 * MOUNTING_RADIUS)
slot_tool = s3d.extrude("Slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), BRACKET_THICKNESS + MOUNTING_HEIGHT + CHAMFER_DIST, both=True)
s3d.cut(body, slot_tool)
mounting = s3d.at(s3d.cylinder("Mounting", 2 * MOUNTING_RADIUS, MOUNTING_HEIGHT), x=-BRACKET_LENGTH / 2 + MOUNTING_RADIUS)
s3d.join(body, mounting)
rib_tool = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, BRACKET_THICKNESS / 2), y=-BRACKET_WIDTH / 2 + RIB_HEIGHT / 2)
ribs = s3d.at(rib_tool, on=s3d.grid(4, 1, RIB_SPACING))
s3d.join(body, ribs)
s3d.chamfer(body, CHAMFER_DIST, edges="top")