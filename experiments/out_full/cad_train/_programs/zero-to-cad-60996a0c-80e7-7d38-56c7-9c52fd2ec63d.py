import sand3d as s3d

TROUGH_LENGTH = 80.0
TROUGH_WIDTH = 30.0
TROUGH_HEIGHT = 20.0
WALL_THICKNESS = 2.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 10.0
SLOT_DEPTH = 3.0
CHAMFER_DISTANCE = 1.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 4.0
RIB_SPACING = 15.0
RIB_DEPTH = 1.0

wall_height = TROUGH_HEIGHT - 3 * WALL_THICKNESS
trough = s3d.box("Trough", TROUGH_LENGTH, TROUGH_WIDTH, wall_height)
interior = s3d.box("Interior", TROUGH_LENGTH - 2 * WALL_THICKNESS, TROUGH_WIDTH - 2 * WALL_THICKNESS, wall_height)
interior = s3d.at(interior, z=WALL_THICKNESS)
s3d.cut(trough, interior)
slot_tool = s3d.box("Side slot tool", SLOT_DEPTH + WALL_THICKNESS, SLOT_WIDTH, SLOT_HEIGHT)
slot_tool = s3d.at(slot_tool, x=TROUGH_LENGTH / 2 - SLOT_DEPTH / 2, z=TROUGH_HEIGHT / 2)
s3d.cut(trough, slot_tool)
rib_tool = s3d.box("Rib recess tool", RIB_DEPTH + WALL_THICKNESS, RIB_WIDTH, RIB_HEIGHT)
rib_tool = s3d.at(rib_tool, x=-TROUGH_LENGTH / 2 + RIB_DEPTH / 2, z=TROUGH_HEIGHT / 2)
rib_tools = s3d.at(rib_tool, on=s3d.grid(5, 1, RIB_SPACING))
s3d.cut(trough, rib_tools)
