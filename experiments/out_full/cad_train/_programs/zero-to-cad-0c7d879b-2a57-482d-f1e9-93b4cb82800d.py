import sand3d as s3d

PLATE_WIDTH = 100
PLATE_HEIGHT = 80
PLATE_THICKNESS = 6
POCKET_WIDTH = 80
POCKET_HEIGHT = 60
POCKET_DEPTH = 3

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=plate.face("top"))