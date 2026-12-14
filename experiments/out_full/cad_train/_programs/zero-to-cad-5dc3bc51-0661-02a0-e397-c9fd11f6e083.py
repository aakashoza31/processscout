import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_THICKNESS = 15.0
HOLE_DIAMETER = 20.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 8.0
CHAMFER_DISTANCE = 2.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 10.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 30.0

rib_center_y = BLOCK_WIDTH / 2 + RIB_WIDTH / 2 - 10
base = s3d.box("Part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_THICKNESS)
base = s3d.at(base, y=-10)
rib = s3d.box("Rib", BLOCK_LENGTH, RIB_WIDTH, RIB_HEIGHT)
rib = s3d.at(rib, y=rib_center_y)
s3d.chamfer(rib, CHAMFER_DISTANCE, edges="side")
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, on=(0, -10))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=[(-30, 0), (30, 0), (-30, 30), (30, 30)])
slot_center_y = BLOCK_WIDTH / 2 - SLOT_WIDTH - 5 - 10
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BLOCK_THICKNESS)
slot = s3d.at(slot, y=slot_center_y)
s3d.cut(base, slot)