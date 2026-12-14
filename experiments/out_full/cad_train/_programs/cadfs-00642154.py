import sand3d as s3d

LENGTH = 12.5
WIDTH = 10
DEPTH = 5
CHAMFER_WIDTH = 1

block = s3d.box("Chamfered block", LENGTH, WIDTH, DEPTH)
s3d.chamfer(block, CHAMFER_WIDTH)