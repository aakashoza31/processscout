import sand3d as s3d

SIDE = 100
EXTRUDE_OFFSET = 25
DEPTH = 100
CHAMFER_WIDTH = 20

block = s3d.box("block", SIDE, SIDE, DEPTH)
s3d.at(block, z=EXTRUDE_OFFSET)
s3d.chamfer(block, CHAMFER_WIDTH, edges="all")