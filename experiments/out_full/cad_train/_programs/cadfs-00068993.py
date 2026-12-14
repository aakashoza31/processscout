import sand3d as s3d

SIDE_LENGTH = 1219.2
BASE_DEPTH = 34.925
BORDER_WIDTH = 19.05
POCKET_DEPTH = 9.525

plate = s3d.box("RecessedSquarePlate", SIDE_LENGTH, SIDE_LENGTH, BASE_DEPTH)
s3d.pocket(plate, s3d.rect(SIDE_LENGTH - 2 * BORDER_WIDTH, SIDE_LENGTH - 2 * BORDER_WIDTH), depth=POCKET_DEPTH, on=plate.face("top"))