import sand3d as s3d

WIDTH = 1218
HEIGHT = 1988
DEPTH = 100
RIM = 20
RECESS_DEPTH = 5

INNER_WIDTH = WIDTH - 2 * RIM
INNER_HEIGHT = HEIGHT - 2 * RIM

plate = s3d.box("RecessedPlate", WIDTH, HEIGHT, DEPTH)
s3d.pocket(plate, s3d.rect(INNER_WIDTH, INNER_HEIGHT), depth=RECESS_DEPTH, on=plate.face("top"))