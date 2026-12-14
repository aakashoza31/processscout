import sand3d as s3d

OUTER_DIA = 80.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
RIB_HEIGHT = 12.0
RIB_THICKNESS = 3.0
MOUNT_HOLE_OFFSET = 20.0
MOUNT_HOLE_DIA = 6.0
COUNTERBORE_DIA = 10.0
COUNTERBORE_DEPTH = 8.0
CHAMFER_SIZE = 1.0
SLOT_LENGTH = 15.0
SLOT_WIDTH = 3.0
SLOT_SPACING = 6.0
NUM_SLOTS = 2

cap = s3d.cylinder("Cap", OUTER_DIA, CAP_HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity", OUTER_DIA - 2 * WALL_THICKNESS, CAP_HEIGHT), z=WALL_THICKNESS)
s3d.cut(cap, cavity)
rib = s3d.at(s3d.tube("Rib", OUTER_DIA - 2 * WALL_THICKNESS, OUTER_DIA - 2 * WALL_THICKNESS - 2 * RIB_THICKNESS, RIB_HEIGHT), z=WALL_THICKNESS)
s3d.join(cap, rib)
s3d.hole(cap, MOUNT_HOLE_DIA, depth=CAP_HEIGHT, on=(MOUNT_HOLE_OFFSET, 0))
slot = s3d.box("VentSlot", SLOT_LENGTH, WALL_THICKNESS - 0.2, SLOT_WIDTH)
slot = s3d.at(slot, y=OUTER_DIA / 2 - WALL_THICKNESS / 2, z=CAP_HEIGHT / 2 - SLOT_SPACING / 2)
slot2 = s3d.at(s3d.copy(slot), z=CAP_HEIGHT / 2 + SLOT_SPACING / 2)
s3d.cut(cap, slot, slot2)
s3d.chamfer(cap, CHAMFER_SIZE, angle=30)