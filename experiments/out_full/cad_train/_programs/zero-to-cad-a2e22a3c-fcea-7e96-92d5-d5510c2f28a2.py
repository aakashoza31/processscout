import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 30.0
BRACKET_THICKNESS = 8.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 6.0
RIB_CLEARANCE = 2.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 6.0
CHAMFER_DIM = 1.0
HOLE_DIA = 5.0
HOLE_SPACING = 30.0
EDGE_CLEARANCE = 3.0
CENTER_HOLE_DIA = 5.0

base = s3d.box("base", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, BRACKET_WIDTH - 2 * RIB_CLEARANCE, RIB_HEIGHT), z=-RIB_HEIGHT)
s3d.join(base, rib)
s3d.hole(base, CENTER_HOLE_DIA)
s3d.hole(base, SLOT_WIDTH, on=(0, 0))
slot_tool = s3d.extrude("slot tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BRACKET_THICKNESS + BRACKET_THICKNESS / 2, both=True)
s3d.cut(base, slot_tool)
s3d.hole(base, HOLE_DIA, on=s3d.grid(2, 1, HOLE_SPACING))
s3d.chamfer(base, CHAMFER_DIM, edges="top")