import sand3d as s3d

PLATE_LENGTH = 100
PLATE_WIDTH = 80
PLATE_THICKNESS = 6
BOSS_RADIUS = 10
L_LEG_WIDTH = 30
L_LEG_HEIGHT = 30
SLOT_LENGTH = 20
SLOT_WIDTH = 5
SLOT_SPACING = 15
NUM_SLOTS = 4
SLOT_OFFSET_X_START = 20
SLOT_OFFSET_Y = 20
RIB_WIDTH = 10
RIB_HEIGHT = 4
RIB_SPACING = 20
RIB_OFFSET = 10
CHAMFER_DIST = 1

base = s3d.at(s3d.box("Base", PLATE_WIDTH, PLATE_LENGTH, PLATE_THICKNESS), z=3)
corner = s3d.at(s3d.box("Corner cut", L_LEG_WIDTH, L_LEG_HEIGHT, PLATE_THICKNESS + 1), x=PLATE_WIDTH / 2 - L_LEG_WIDTH, y=PLATE_LENGTH / 2 - L_LEG_HEIGHT, z=6)
s3d.cut(base, corner)
slot_span = SLOT_LENGTH + (NUM_SLOTS - 1) * SLOT_SPACING
slot_center_x = SLOT_OFFSET_X_START - PLATE_WIDTH / 2 + (NUM_SLOTS - 1) * SLOT_SPACING / 2
slot_center_y = SLOT_OFFSET_Y - PLATE_LENGTH / 2
slot_tool = s3d.at(s3d.box("Slot cut", slot_span, SLOT_WIDTH, PLATE_THICKNESS + 1), x=slot_center_x, y=slot_center_y, z=6)
s3d.cut(base, slot_tool)
rib_depth = PLATE_THICKNESS / 2
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, rib_depth), on=[s3d.Frame((-PLATE_WIDTH / 2 + RIB_OFFSET + RIB_SPACING, 0, 0)), s3d.Frame((-PLATE_WIDTH / 2 + RIB_OFFSET + 2 * RIB_SPACING, 0, 0)), s3d.Frame((-PLATE_WIDTH / 2 + RIB_OFFSET + 3 * RIB_SPACING, 0, 0))], z=0)
s3d.join(base, ribs)
s3d.chamfer(base, CHAMFER_DIST, angle=1)