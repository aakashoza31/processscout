import sand3d as s3d

HALF_WIDTH = 55.11
HALF_LENGTH = 56.06
DEPTH = 17.56
CORNER_CHAMFER = 8.0

plate = s3d.extrude("ChamferedPlate", s3d.rect(2 * HALF_WIDTH, 2 * HALF_LENGTH, chamfer=CORNER_CHAMFER), DEPTH)