import sand3d as s3d

BASE_WIDTH = 80.0
BASE_HEIGHT = 50.0
THICKNESS = 8.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 20.0
SLOT_OFFSET_X = 12.0
SLOT_OFFSET_Y = 2.0
BRACE_INSET = 5.0
BRACE_THICKNESS = 4.0
EDGE_CHAMFER = 0.8

base = s3d.box("AudioAmpBracket", BASE_WIDTH, BASE_HEIGHT, THICKNESS)
slot_tool = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), THICKNESS + 2)
slot_tools = s3d.at(slot_tool, z=-1, on=s3d.grid(2, 2, BASE_WIDTH - 2 * SLOT_OFFSET_X, BASE_HEIGHT - 2 * SLOT_OFFSET_Y))
s3d.cut(base, slot_tools)
brace = s3d.at(s3d.box("Brace", BASE_WIDTH - 2 * BRACE_INSET, BASE_HEIGHT - 2 * BRACE_INSET, BRACE_THICKNESS), z=THICKNESS - BRACE_THICKNESS)
s3d.join(base, brace)
s3d.chamfer(base, EDGE_CHAMFER, angle=30)
