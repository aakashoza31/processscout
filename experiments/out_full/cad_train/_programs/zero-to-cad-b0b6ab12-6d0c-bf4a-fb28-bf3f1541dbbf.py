import sand3d as s3d

R_INNER = 30.0
WALL_THICKNESS = 8.0
JAW_HEIGHT = 80.0
CHAMFER_DIST = 4.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 30.0
NUM_SLOTS = 6
BOLT_HOLE_DIA = 5.0
FILLET_RADIUS = 2.0

R_OUTER = R_INNER + WALL_THICKNESS
SLOT_DEPTH = WALL_THICKNESS + 0.2
SLOT_X = R_OUTER - WALL_THICKNESS / 2
SLOT_SPACING = (JAW_HEIGHT - SLOT_HEIGHT) / (NUM_SLOTS - 1)
TOP_FILLET_START = JAW_HEIGHT - FILLET_RADIUS * 2

profile = s3d.poly([
    (R_OUTER - CHAMFER_DIST, 0),
    (R_OUTER, CHAMFER_DIST),
    (R_OUTER, TOP_FILLET_START),
    s3d.arc(center=(R_OUTER - FILLET_RADIUS, TOP_FILLET_START), r=FILLET_RADIUS, start=0, end=90),
    (R_INNER + FILLET_RADIUS, JAW_HEIGHT),
    s3d.arc(center=(R_INNER + FILLET_RADIUS, TOP_FILLET_START), r=FILLET_RADIUS, start=90, end=180),
    (R_INNER, 0),
])
jaw = s3d.revolve("Jaw", profile)
slot_tool = s3d.box("SlotCutter", SLOT_WIDTH, SLOT_HEIGHT, SLOT_DEPTH)
slot_frames = s3d.grid(1, NUM_SLOTS, 0, SLOT_SPACING)
slot_tools = s3d.at(slot_tool, x=SLOT_X, on=slot_frames)
s3d.cut(jaw, slot_tools)