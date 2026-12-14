import sand3d as s3d

BLOCK_WIDTH = 90
BLOCK_DEPTH = 30
BLOCK_HEIGHT = 30
FILLET_RADIUS = 3
CHAMFER_DIST = 0.5
DOVETAIL_DEPTH = 8
DOVETAIL_WIDTH_BOTTOM = 20
CUTTER_EXTRA_DEPTH = 1

block = s3d.box("Block", BLOCK_WIDTH, BLOCK_DEPTH, BLOCK_HEIGHT)
s3d.fillet(block, FILLET_RADIUS, edges="side")
s3d.chamfer(block, CHAMFER_DIST, edges="top")
profile = s3d.poly([(0, 0), (DOVETAIL_WIDTH_BOTTOM, -DOVETAIL_WIDTH_BOTTOM / 2), (DOVETAIL_WIDTH_BOTTOM, DOVETAIL_WIDTH_BOTTOM / 2)])
side_frame = s3d.Frame((BLOCK_WIDTH / 2 - DOVETAIL_DEPTH - CUTTER_EXTRA_DEPTH / 2, 0, BLOCK_HEIGHT), normal=(1, 0, 0), up=(0, 0, 1))
cutter = s3d.extrude("Dovetail cutter", profile, DOVETAIL_DEPTH + CUTTER_EXTRA_DEPTH, on=side_frame)
s3d.cut(block, cutter)