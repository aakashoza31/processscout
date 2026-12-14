import sand3d as s3d

PLATE_LENGTH = 40
PLATE_WIDTH = 20
PLATE_HEIGHT = 6
HOLE_DIAMETER = 6
HOLE_DEPTH = 4

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_HEIGHT)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=plate.face("top"))