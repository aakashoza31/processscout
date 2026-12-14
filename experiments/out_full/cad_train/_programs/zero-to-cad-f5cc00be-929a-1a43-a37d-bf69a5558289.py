import sand3d as s3d

BASE_LENGTH = 80
BASE_WIDTH = 50
BASE_THICKNESS = 8
GROOVE_WIDTH = 8
GROOVE_DEPTH = 3

plate = s3d.box("Plate", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.pocket(plate, s3d.rect(BASE_LENGTH - 2 * GROOVE_WIDTH, BASE_WIDTH), depth=GROOVE_DEPTH, on=plate.face("top"))