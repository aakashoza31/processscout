import sand3d as s3d

HOLDER_LENGTH = 80.0
HOLDER_WIDTH = 40.0
HOLDER_HEIGHT = 30.0
WALL_THICKNESS = 3.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 10.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
SPLIT_GAP = 2.0
CHAMFER_SIZE = 0.2
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 8.0

holder = s3d.box("Holder", HOLDER_WIDTH, HOLDER_LENGTH, HOLDER_HEIGHT)
interior = s3d.box("Interior", HOLDER_WIDTH - 2 * WALL_THICKNESS, HOLDER_LENGTH - 2 * WALL_THICKNESS, HOLDER_HEIGHT)
s3d.cut(holder, interior)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, HOLDER_LENGTH - 2 * WALL_THICKNESS, RIB_HEIGHT), z=WALL_THICKNESS)
s3d.join(holder, rib)
slot_y = HOLDER_LENGTH / 2 - WALL_THICKNESS - SLOT_LENGTH / 2
slot = s3d.at(s3d.box("Slot", SLOT_WIDTH, SLOT_LENGTH, HOLDER_HEIGHT), y=slot_y)
s3d.cut(holder, slot)
groove = s3d.at(s3d.box("Groove", SPLIT_GAP, HOLDER_LENGTH, WALL_THICKNESS / 2), x=HOLDER_WIDTH / 2 - WALL_THICKNESS / 2)
s3d.cut(holder, groove)
s3d.chamfer(holder, CHAMFER_SIZE, edges="all", angle=1)