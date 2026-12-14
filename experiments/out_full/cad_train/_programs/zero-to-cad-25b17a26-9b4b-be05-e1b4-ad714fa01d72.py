import sand3d as s3d

BOARD_LENGTH = 100.0
BOARD_WIDTH = 60.0
THICKNESS = 3.0
WALL_THICKNESS = 4.0
CHANNEL_WIDTH = 30.0
CHANNEL_HEIGHT = BOARD_WIDTH - 2 * WALL_THICKNESS
SLOT_LENGTH = 12.0
SLOT_SPACING = 15.0
NUM_SLOTS = 4
CHAMFER_DIST = 0.5
HOLE_DIAMETER = 5.0
HOLE_MARGIN = 8.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 2.0
RIB_SPACING = 20.0

plate = s3d.box("base", BOARD_LENGTH, BOARD_WIDTH, THICKNESS)
channel = s3d.at(s3d.box("channel", CHANNEL_WIDTH, CHANNEL_HEIGHT, THICKNESS))
s3d.cut(plate, channel)

slot_x = -BOARD_LENGTH / 2 + HOLE_MARGIN + SLOT_LENGTH / 2
slot_y = CHANNEL_WIDTH / 2 + WALL_THICKNESS / 2
slot = s3d.box("slot", SLOT_LENGTH, WALL_THICKNESS, THICKNESS)
s3d.cut(plate,
    s3d.at(s3d.copy(slot), x=slot_x, y=slot_y),
    s3d.at(s3d.copy(slot), x=slot_x + SLOT_SPACING, y=-slot_y),
    s3d.at(s3d.copy(slot), x=slot_x + 2 * SLOT_SPACING, y=slot_y),
    s3d.at(slot, x=slot_x + 3 * SLOT_SPACING, y=-slot_y))

s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, BOARD_LENGTH - 2 * HOLE_MARGIN, BOARD_WIDTH - 2 * HOLE_MARGIN))

rib_count = int(BOARD_LENGTH // RIB_SPACING)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, CHANNEL_HEIGHT, RIB_HEIGHT),
              on=s3d.grid(rib_count, 1, RIB_SPACING), z=THICKNESS / 2)
s3d.join(plate, ribs)
s3d.chamfer(plate, CHAMFER_DIST, edges="top")