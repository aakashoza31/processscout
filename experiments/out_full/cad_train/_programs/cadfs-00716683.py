import sand3d as s3d

WIDTH = -715.9 - (-925.9)
HEIGHT = 106.92 - (-103.08)
CORNER_CHAMFER = 8.0
THICKNESS = 4.0
OFFSET = 25.0

plate = s3d.extrude("Plate", s3d.rect(WIDTH, HEIGHT, chamfer=CORNER_CHAMFER), THICKNESS)
s3d.at(plate, z=OFFSET)