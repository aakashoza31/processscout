import sand3d as s3d

WIDTH = 200
DEPTH = 200
EXTRUSION_DEPTH = 135
EXTRUSION_OFFSET = 25
CHAMFER_WIDTH = 10

block = s3d.box("block", WIDTH, DEPTH, EXTRUSION_DEPTH)
s3d.chamfer(block, CHAMFER_WIDTH, edges="all", angle=45)
s3d.at(block, z=EXTRUSION_OFFSET)