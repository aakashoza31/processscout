import sand3d as s3d

WIDTH = 20
DEPTH = 20
THICKNESS = 5
CHAMFER_SIZE = 1

solid = s3d.box("solid", WIDTH, DEPTH, THICKNESS)
s3d.chamfer(solid, CHAMFER_SIZE, angle=45)