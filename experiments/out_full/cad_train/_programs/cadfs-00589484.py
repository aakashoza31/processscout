import sand3d as s3d

PLATE_LENGTH = 1000
PLATE_WIDTH = 530
PLATE_THICKNESS = 30
POCKET_RADIUS = 250
POCKET_DEPTH = 15
CENTER_HOLE_RADIUS = 3
CENTER_HOLE_DEPTH = 5

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.pocket(plate, s3d.circle(POCKET_RADIUS * 2), depth=POCKET_DEPTH, on=plate.face("top"))
s3d.hole(plate, CENTER_HOLE_RADIUS * 2, depth=CENTER_HOLE_DEPTH, on=plate.face("top"))