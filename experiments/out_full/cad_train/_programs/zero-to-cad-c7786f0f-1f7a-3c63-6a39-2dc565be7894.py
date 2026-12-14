import sand3d as s3d

BASE_WIDTH = 80
BASE_DEPTH = 80
BASE_HEIGHT = 5
UPPER_WIDTH = 70
UPPER_DEPTH = 70
UPPER_HEIGHT = 8

plate = s3d.extrude("SteppedPlate", s3d.rect(BASE_WIDTH, BASE_DEPTH), BASE_HEIGHT)
upper = s3d.at(s3d.extrude("Upper", s3d.rect(UPPER_WIDTH, UPPER_DEPTH), UPPER_HEIGHT), z=BASE_HEIGHT)
s3d.join(plate, upper)