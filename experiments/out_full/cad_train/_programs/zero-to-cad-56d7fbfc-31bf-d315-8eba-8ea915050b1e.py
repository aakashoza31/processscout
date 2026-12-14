import sand3d as s3d

BLOCK_LENGTH = 70.0
BLOCK_WIDTH = 45.0
BLOCK_THICKNESS = 12.0
SEAT_DIAMETER = 30.0
SEAT_DEPTH = 5.0
SLOT_LENGTH = 50.0
SLOT_WIDTH = 4.0
SLOT_DEPTH = 6.0
MOUNT_HOLE_DIA = 5.0
CBORE_OUTER_RADIUS = 5.0
CBORE_DEPTH = 2.0
CORNER_PADDING = 10.0
EDGE_FILLET_RADIUS = 3.0
TOP_CHAMFER = 0.8

block = s3d.extrude("block", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, r=EDGE_FILLET_RADIUS), BLOCK_THICKNESS - TOP_CHAMFER)
top_bevel = s3d.extrude("top_bevel", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, r=EDGE_FILLET_RADIUS), TOP_CHAMFER, taper=45)
block = s3d.at(block, z=0)
top_bevel = s3d.at(top_bevel, z=BLOCK_THICKNESS - TOP_CHAMFER)
s3d.join(block, top_bevel)
s3d.hole(block, SEAT_DIAMETER, depth=SEAT_DEPTH, on=s3d.Frame((0, 0, BLOCK_THICKNESS)))
slot = s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, SLOT_DEPTH)
slot = s3d.at(slot, z=BLOCK_THICKNESS - SLOT_DEPTH)
s3d.cut(block, slot)
offset_slot_y = BLOCK_WIDTH / 2 - SLOT_WIDTH / 2 - CORNER_PADDING
upper_slot = s3d.at(s3d.box("offset_slot", SLOT_LENGTH, SLOT_WIDTH, SLOT_DEPTH), y=offset_slot_y, z=BLOCK_THICKNESS - SLOT_DEPTH)
s3d.cut(block, upper_slot)
mount_x = (BLOCK_LENGTH - 2 * CORNER_PADDING) / 2
mount_y = (BLOCK_WIDTH - 2 * CORNER_PADDING) / 2
mounts = s3d.grid(2, 2, 2 * mount_x, 2 * mount_y)
s3d.hole(block, MOUNT_HOLE_DIA, on=mounts, depth=BLOCK_THICKNESS + TOP_CHAMFER)
s3d.hole(block, MOUNT_HOLE_DIA, on=mounts, depth=CBORE_DEPTH, cbore=(2 * CBORE_OUTER_RADIUS, CBORE_DEPTH))