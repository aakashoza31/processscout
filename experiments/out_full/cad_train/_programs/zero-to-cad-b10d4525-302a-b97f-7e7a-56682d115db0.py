import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
RIM_WIDTH = 10.0
CHAMFER_DISTANCE = 1.0
SLOT_LENGTH = 12.0
SLOT_WIDTH = 2.0
SLOT_SPACING_X = 4.0
SLOT_SPACING_Y = 4.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 15.0
BOSS_RADIUS = 5.0
BOSS_HEIGHT = 2.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 3.0

INNER_LEN = PLATE_LENGTH - 2 * RIM_WIDTH
INNER_WID = PLATE_WIDTH - 2 * RIM_WIDTH
NX = int((INNER_LEN + SLOT_SPACING_X) // (SLOT_LENGTH + SLOT_SPACING_X))
NY = int((INNER_WID + SLOT_SPACING_Y) // (SLOT_WIDTH + SLOT_SPACING_Y))
SLOT_PITCH_X = SLOT_LENGTH + SLOT_SPACING_X
SLOT_PITCH_Y = SLOT_WIDTH + SLOT_SPACING_Y

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS, both=True)
s3d.hole(plate, SLOT_WIDTH, on=s3d.grid(NX, NY, SLOT_PITCH_X, SLOT_PITCH_Y), depth=PLATE_THICKNESS + 2 * CHAMFER_DISTANCE)
# Widen each slot's central run to the specified end-to-end length using a slot profile.
# slot() is centred, round-ended, with length along X.
slot_tool = s3d.extrude("slot_tool", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2 * CHAMFER_DISTANCE, both=True)
s3d.cut(plate, s3d.at(slot_tool, on=s3d.grid(NX, NY, SLOT_PITCH_X, SLOT_PITCH_Y)))
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET, PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET))
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_THICKNESS / 2)
s3d.join(plate, boss)
ribs = s3d.at(s3d.box("rib_x", RIB_THICKNESS, INNER_WID, RIB_HEIGHT), x=INNER_LEN / 2 - RIB_THICKNESS / 2, z=0)
rib_left = s3d.at(s3d.copy(ribs), x=-INNER_LEN / 2 + RIB_THICKNESS / 2)
rib_y = s3d.at(s3d.box("rib_y", INNER_LEN, RIB_THICKNESS, RIB_HEIGHT), y=INNER_WID / 2 - RIB_THICKNESS / 2, z=0)
rib_bottom = s3d.at(s3d.copy(rib_y), y=-INNER_WID / 2 + RIB_THICKNESS / 2)
s3d.join(plate, ribs, rib_left, rib_y, rib_bottom)