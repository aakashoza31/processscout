import sand3d as s3d
TUBE_LENGTH = 80.0
OUTER_SIZE = 50.0
CHAMFER_SIZE = 1.0
solid = s3d.box("Square tube", OUTER_SIZE, OUTER_SIZE, TUBE_LENGTH)
s3d.chamfer(solid, CHAMFER_SIZE, angle=30)