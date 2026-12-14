import sand3d as s3d

TOTAL_LENGTH = 80.0
TOTAL_WIDTH = 40.0
THICKNESS = 12.0
PIN_DIAMETER = 10.0
PIN_EXTENSION = 6.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 8.0
SLOT_DEPTH = 12.0
CHAMFER_DIM = 0.8
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 15.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 4.0
POCKET_DEPTH = 3.0

base = s3d.extrude("base", s3d.rect(TOTAL_LENGTH, TOTAL_WIDTH, chamfer=CHAMFER_DIM), THICKNESS)
pin = s3d.at(s3d.cylinder("pin", PIN_DIAMETER, THICKNESS / 2 + PIN_EXTENSION), z=THICKNESS / 2)
s3d.join(base, pin)

slot = s3d.box("slot cutter", SLOT_LENGTH, SLOT_DEPTH + 1.0, SLOT_WIDTH)
s3d.cut(base,
    s3d.at(s3d.copy(slot), y=TOTAL_WIDTH / 2 - SLOT_DEPTH / 2 + 0.5, z=THICKNESS / 2 - SLOT_WIDTH / 2),
    s3d.at(s3d.copy(slot), y=-TOTAL_WIDTH / 2 + SLOT_DEPTH / 2 - 0.5, z=THICKNESS / 2 - SLOT_WIDTH / 2))
s3d.delete(slot)

s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, TOTAL_LENGTH - 2 * MOUNT_HOLE_OFFSET))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, TOTAL_WIDTH, RIB_HEIGHT), on=s3d.grid(4, 1, TOTAL_LENGTH / 5))
s3d.join(base, ribs)

pocket = s3d.box("underside pocket cutter", TOTAL_LENGTH * 0.4, TOTAL_WIDTH * 0.6, POCKET_DEPTH + 1.0)
s3d.cut(base, s3d.at(pocket, z=-1.0))