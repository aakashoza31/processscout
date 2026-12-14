import sand3d as s3d

BLOCK_LEN = 80.0
BLOCK_WID = 40.0
BLOCK_HGT = 20.0
OPENING_LEN = 30.0
OPENING_HGT = 8.0
OPENING_CENTER_OFFSET = 10.0
CUT_DEPTH = 5.0

block = s3d.box("block", BLOCK_LEN, BLOCK_WID, BLOCK_HGT)
clearance = CUT_DEPTH / 1000.0
cutter_depth = CUT_DEPTH + clearance
cutter = s3d.extrude("opening_cutter", s3d.rect(OPENING_LEN, OPENING_HGT), cutter_depth)
cutter = s3d.at(cutter, y=BLOCK_WID / 2 + clearance, z=BLOCK_HGT / 2 - OPENING_HGT / 2, rx=90)
s3d.cut(block, cutter)