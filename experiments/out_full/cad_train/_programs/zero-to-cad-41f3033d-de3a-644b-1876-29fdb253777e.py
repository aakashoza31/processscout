import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 8.0
CHAMFER_DISTANCE = 0.8

plate = s3d.extrude("mesh", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_THICKNESS, taper=0)