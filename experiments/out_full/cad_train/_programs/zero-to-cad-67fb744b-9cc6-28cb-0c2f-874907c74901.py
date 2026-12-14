import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 15.0
WALL_THICKNESS = 3.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 40.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0
HOLE_OFFSET_Y = 20.0
CHAMFER_DISTANCE = 2.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 6.0
RIB_SPACING = 20.0
SLOT_DEPTH = BLOCK_HEIGHT

base_profile = s3d.poly([(-BLOCK_LENGTH / 2 + CHAMFER_DISTANCE, BLOCK_WIDTH / 2), (BLOCK_LENGTH / 2 - CHAMFER_DISTANCE, BLOCK_WIDTH / 2), (BLOCK_LENGTH / 2, BLOCK_WIDTH / 2 - CHAMFER_DISTANCE), (BLOCK_LENGTH / 2, -BLOCK_WIDTH / 2), (-BLOCK_LENGTH / 2, -BLOCK_WIDTH / 2), (-BLOCK_LENGTH / 2, BLOCK_WIDTH / 2 - CHAMFER_DISTANCE)])
base = s3d.extrude("Base", base_profile, BLOCK_HEIGHT)
slot_frame = s3d.Frame((0, BLOCK_WIDTH / 2, BLOCK_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1))
slot = s3d.extrude("Slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), SLOT_DEPTH, on=slot_frame)
s3d.cut(base, slot)
num_ribs = int((BLOCK_LENGTH - 2 * WALL_THICKNESS) // (RIB_SPACING + RIB_WIDTH))
if num_ribs < 1:
    num_ribs = 1
rib_span = (num_ribs - 1) * (RIB_SPACING + RIB_WIDTH)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, BLOCK_WIDTH - 2 * WALL_THICKNESS, RIB_HEIGHT), on=s3d.grid(num_ribs, 1, RIB_SPACING + RIB_WIDTH), z=BLOCK_HEIGHT)
s3d.join(base, ribs)