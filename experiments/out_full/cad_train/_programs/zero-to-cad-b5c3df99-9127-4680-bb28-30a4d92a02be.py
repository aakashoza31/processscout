import sand3d as s3d

LENGTH = 80
WIDTH = 30
THICKNESS = 6
SLOT_LENGTH = 10
SLOT_WIDTH = 4

plate = s3d.extrude("plate", s3d.rect(LENGTH, WIDTH), THICKNESS)
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=THICKNESS, on=s3d.grid(2, 1, 20))
