import sand3d as s3d

WIDTH = 80.0
HEIGHT = 60.0
THICKNESS = 8.0
HOLE_DIAMETER = 10.0
EMBOSS_DIAMETER = 6.0
EMBOSS_DEPTH = 1.2
CHAMFER_DISTANCE = 1.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 30.0
SLOT_DEPTH = 4.0

plate = s3d.extrude("result", s3d.rect(WIDTH, HEIGHT, chamfer=CHAMFER_DISTANCE), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER)
s3d.pocket(plate, s3d.circle(EMBOSS_DIAMETER), depth=EMBOSS_DEPTH, on=s3d.grid(3, 3, WIDTH / 3, HEIGHT / 3))
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=SLOT_DEPTH)