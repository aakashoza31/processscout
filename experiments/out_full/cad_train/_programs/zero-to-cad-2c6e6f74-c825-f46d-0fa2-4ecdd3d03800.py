import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 30.0
BASE_THICKNESS = 4.0
BASE_CORNER_RADIUS = 3.0

plate = s3d.extrude("BasePlate", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=BASE_CORNER_RADIUS), BASE_THICKNESS)
s3d.chamfer(plate, 1.0, edges="top bottom", angle=45)