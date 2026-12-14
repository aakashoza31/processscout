import sand3d as s3d
LENGTH = 500
WIDTH = 400
DEPTH = 370
OFFSET = 25
CHAMFER_WIDTH = 30
solid = s3d.box("Chamfered solid", LENGTH, WIDTH, DEPTH)
s3d.at(solid, z=OFFSET)
s3d.chamfer(solid, CHAMFER_WIDTH, edges="all")