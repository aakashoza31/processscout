import sand3d as s3d

HOUSING_LENGTH = 80.0
HOUSING_WIDTH = 50.0
HOUSING_HEIGHT = 40.0
WALL_THICKNESS = 4.0
VENT_GAP = 2.0
VENT_SLOT_WIDTH = 6.0
VENT_SLOT_HEIGHT = 2.0
VENT_SLOT_SPACING = 8.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 10.0
CHAMFER_SIZE = 0.8

body = s3d.box("BatteryHousing", HOUSING_LENGTH, HOUSING_WIDTH, HOUSING_HEIGHT)
s3d.cut(body, s3d.at(s3d.box("Interior", HOUSING_LENGTH - 2 * WALL_THICKNESS, HOUSING_WIDTH - 2 * WALL_THICKNESS, HOUSING_HEIGHT + WALL_THICKNESS), z=-WALL_THICKNESS / 2))
slots = s3d.grid(1, 3, on=s3d.Frame((HOUSING_LENGTH / 2 - WALL_THICKNESS / 2, -9, 0)))
# Build the cutter relative to the right-side face; its local width is along Y and height along Z.
slot_tool = s3d.at(s3d.box("VentSlot", WALL_THICKNESS + VENT_GAP, VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT), x=0)
s3d.cut(body, s3d.at(slot_tool, on=slots))
s3d.chamfer(body, CHAMFER_SIZE, angle=30)