import sand3d as s3d

WIDTH = 76.2
THICKNESS = 4.763
HEIGHT = 482.6
SLOT_WIDTH = 9.0
SLOT_LENGTH = 76.0
SMALL_HOLE = 3.0

plate = s3d.box("plate", WIDTH, THICKNESS, HEIGHT)
s3d.hole(plate, SLOT_WIDTH, depth=THICKNESS, on=s3d.Frame((0, 0, HEIGHT / 2)).turn(rx=90))
