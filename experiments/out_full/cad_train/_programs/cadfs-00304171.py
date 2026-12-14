import sand3d as s3d

LENGTH = 8300
WIDTH = 260
DEPTH = 120
CHAMFER_WIDTH = 120

solid = s3d.box("ChamferedSolid", LENGTH, WIDTH, DEPTH)
s3d.chamfer(solid, CHAMFER_WIDTH, edges="top", angle=45)
