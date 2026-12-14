import sand3d as s3d

SIDE_LENGTH = 462.0
BASE_DEPTH = 12.0
GROOVE_DEPTH = 6.0
GROOVE_WIDTH = 5.0
GROOVE_OFFSET = 10.0

plate = s3d.extrude("SquarePlate", s3d.rect(SIDE_LENGTH, SIDE_LENGTH), BASE_DEPTH)
s3d.pocket(plate, s3d.rect(GROOVE_WIDTH, SIDE_LENGTH), depth=GROOVE_DEPTH, on=s3d.grid(2, 1, SIDE_LENGTH - 2 * GROOVE_OFFSET - GROOVE_WIDTH).move(x=0))