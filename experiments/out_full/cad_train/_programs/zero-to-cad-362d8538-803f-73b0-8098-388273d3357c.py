import sand3d as s3d

HOUSING_LENGTH = 80.0
HOUSING_WIDTH = 50.0
HOUSING_HEIGHT = 30.0
WALL_THICKNESS = 3.0
TOP_THICKNESS = WALL_THICKNESS
SLOT_WIDTH = 6.0
SLOT_DEPTH = WALL_THICKNESS
SLOT_LENGTH = 20.0
FILLET_RADIUS = 4.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 30.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = HOUSING_HEIGHT - TOP_THICKNESS - 5.0

housing = s3d.box("housing", HOUSING_LENGTH, HOUSING_WIDTH, HOUSING_HEIGHT)
s3d.fillet(housing, FILLET_RADIUS, edges="top")
cavity = s3d.box("inner cavity", HOUSING_LENGTH - 2 * WALL_THICKNESS, HOUSING_WIDTH - 2 * WALL_THICKNESS, HOUSING_HEIGHT - TOP_THICKNESS + WALL_THICKNESS / 10)
s3d.cut(housing, cavity)
slots = s3d.box("side slots", SLOT_DEPTH + WALL_THICKNESS / 10, SLOT_WIDTH, SLOT_LENGTH)
s3d.at(slots, x=-HOUSING_LENGTH / 2 + WALL_THICKNESS / 2, z=(HOUSING_HEIGHT - SLOT_LENGTH) / 2)
slots_right = s3d.at(s3d.copy(slots), x=HOUSING_LENGTH / 2 - WALL_THICKNESS / 2)
s3d.cut(housing, slots, slots_right)
hole_tool = s3d.cylinder("mounting hole tool", MOUNT_HOLE_DIA, WALL_THICKNESS + 0.2)
s3d.at(hole_tool, x=-MOUNT_HOLE_SPACING / 2, y=HOUSING_WIDTH / 2 - WALL_THICKNESS / 2, z=HOUSING_HEIGHT / 2 - (WALL_THICKNESS + 0.2) / 2, rx=90)
hole_right = s3d.at(s3d.copy(hole_tool), x=MOUNT_HOLE_SPACING / 2)
s3d.cut(housing, hole_tool, hole_right)
rib = s3d.box("internal rib", RIB_THICKNESS, HOUSING_WIDTH - 2 * WALL_THICKNESS, RIB_HEIGHT)
s3d.at(rib, z=WALL_THICKNESS + RIB_HEIGHT / 2)
s3d.join(housing, rib)
s3d.chamfer(housing, CHAMFER_DISTANCE, edges="bottom")