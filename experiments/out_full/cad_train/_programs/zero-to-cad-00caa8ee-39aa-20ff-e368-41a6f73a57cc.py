import sand3d as s3d

BLOCK_LEN = 70.0
BLOCK_WID = 40.0
BLOCK_HGT = 20.0
CYL_RAD = 8.0
SLOT_LEN = 30.0
SLOT_WID = 6.0
SLOT_OFFSET = BLOCK_WID / 2 - SLOT_WID / 2 - 5.0
MOUNT_HOLE_RAD = 3.0
MOUNT_HOLE_SPACING_X = BLOCK_LEN - 20.0
MOUNT_HOLE_SPACING_Y = BLOCK_WID - 20.0
CHAMFER_SIZE = 1.0
TOP_POCKET_RAD = 5.0
TOP_POCKET_DEPTH = 4.0
TOP_SLOT_LEN = BLOCK_LEN - 20.0
TOP_SLOT_WID = 4.0
TOP_SLOT_DEPTH = 3.0
TOP_SLOT_OFFSET = 10.0

part = s3d.box("Part", BLOCK_LEN, BLOCK_WID, BLOCK_HGT)
s3d.hole(part, CYL_RAD * 2, cbore=(TOP_POCKET_RAD * 2, TOP_POCKET_DEPTH))
s3d.hole(part, MOUNT_HOLE_RAD * 2, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y))
slots = s3d.extrude("Through slot", s3d.rect(SLOT_LEN, SLOT_WID), BLOCK_HGT, both=True)
slots = s3d.at(slots, on=[s3d.Frame((0, SLOT_OFFSET, BLOCK_HGT / 2)), s3d.Frame((0, -SLOT_OFFSET, BLOCK_HGT / 2))])
s3d.cut(part, slots)
top_slots = s3d.extrude("Top slot", s3d.rect(TOP_SLOT_LEN, TOP_SLOT_WID), TOP_SLOT_DEPTH, both=True)
top_slots = s3d.at(top_slots, on=[s3d.Frame((0, TOP_SLOT_OFFSET, BLOCK_HGT - TOP_SLOT_DEPTH / 2)), s3d.Frame((0, -TOP_SLOT_OFFSET, BLOCK_HGT - TOP_SLOT_DEPTH / 2))])
s3d.cut(part, top_slots)
s3d.chamfer(part, CHAMFER_SIZE, edges="side")