import sand3d as s3d

BLOCK_X = 30
BLOCK_Y = 30
BLOCK_Z = 10
CHAMFER_SIZE = 1

block = s3d.box("block", BLOCK_X, BLOCK_Y, BLOCK_Z)
s3d.chamfer(block, CHAMFER_SIZE, edges="side")