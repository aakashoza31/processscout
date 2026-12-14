import sand3d as s3d

HALF_WIDTH = 31.66
HALF_DEPTH = 30.81
EXTRUSION_DEPTH = 25
CHAMFER_WIDTH = 5

block = s3d.box("Block", 2 * HALF_WIDTH, 2 * HALF_DEPTH, EXTRUSION_DEPTH)
s3d.chamfer(block, CHAMFER_WIDTH, edges="side")