import sand3d as s3d
import math

BLOCK_LEN = 80.0
BLOCK_WID = 50.0
BLOCK_HGT = 20.0
RIB_HGT = 10.0
RIB_WID = 15.0
RIB_LEN = BLOCK_LEN - 10.0
HOLE_DIA = 6.0
TAP_CLEARANCE = 5.5
CSK_HEAD_DIA = 10.0
CSK_ANGLE = 82.0
BEVEL_CHAMFER = 3.0
SLOT_LEN = 30.0
SLOT_WID = 5.0
CUTTER_EXTRA = 1.0
CSK_DEPTH = ((CSK_HEAD_DIA - TAP_CLEARANCE) / 2.0) / math.tan(math.radians(CSK_ANGLE / 2.0))
CUTTER_DEPTH = BLOCK_HGT + 2.0

part = s3d.box("Part", BLOCK_LEN, BLOCK_WID, BLOCK_HGT)
rib = s3d.at(s3d.box("Rib", RIB_LEN, RIB_WID, RIB_HGT), z=BLOCK_HGT)
s3d.join(part, rib)
s3d.hole(part, HOLE_DIA, on=(0, 0), depth=BLOCK_HGT + RIB_HGT)

hole_x = -20.0
hole_y = -10.0
hole = s3d.hole(part, TAP_CLEARANCE, on=(hole_x, hole_y), depth=CUTTER_DEPTH)
s3d.hole(part, TAP_CLEARANCE, on=(hole_x, hole_y), depth=CUTTER_DEPTH, csk=(CSK_HEAD_DIA, CSK_ANGLE))

slot = s3d.box("Slot tool", SLOT_LEN, SLOT_DEPTH if False else BLOCK_HGT + CUTTER_EXTRA, SLOT_WID)
slot = s3d.at(slot, x=0, y=BLOCK_WID / 2 - (BLOCK_HGT + CUTTER_EXTRA) / 2, z=BLOCK_HGT / 2 - SLOT_WID / 2)
s3d.cut(part, slot)
s3d.chamfer(part, BEVEL_CHAMFER, edges="side")