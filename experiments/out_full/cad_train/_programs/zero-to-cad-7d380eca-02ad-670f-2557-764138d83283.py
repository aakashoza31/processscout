import sand3d as s3d

BASE_WIDTH = 30
BASE_HEIGHT = 20
THICKNESS = 2
CIRCLE_RADIUS = 5
HOLE_WIDTH = 10
HOLE_HEIGHT = 5

plate = s3d.extrude("mesh", s3d.rect(BASE_WIDTH, BASE_HEIGHT), THICKNESS)
s3d.pocket(plate, s3d.rect(HOLE_WIDTH, HOLE_HEIGHT), depth=THICKNESS, on=plate.face("top"))