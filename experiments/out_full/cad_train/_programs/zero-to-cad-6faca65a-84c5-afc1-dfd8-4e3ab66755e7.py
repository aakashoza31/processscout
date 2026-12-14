import sand3d as s3d

BASE_WIDTH = 80
BASE_DEPTH = 40
BASE_HEIGHT = 10
OPENING_WIDTH = 30
OPENING_DEPTH = 20

plate = s3d.extrude("result", s3d.rect(BASE_WIDTH, BASE_DEPTH), BASE_HEIGHT)
s3d.pocket(plate, s3d.rect(OPENING_WIDTH, OPENING_DEPTH), depth=BASE_HEIGHT, on=plate.face("top"))