import sand3d as s3d

HALF_WIDTH = 1.35
HALF_LENGTH = 1.6
BASE_THICKNESS = 0.5
RAISED_HALF_LENGTH = 1.03
RAISED_HEIGHT = 0.6
NOTCH_RADIUS = 0.35
NOTCH_OFFSET = 0.69
EDGE_ROUND = 0.1

base = s3d.extrude("Plate", s3d.rect(2 * HALF_WIDTH, 2 * HALF_LENGTH), BASE_THICKNESS)
s3d.hole(base, 2 * NOTCH_RADIUS, on=s3d.grid(2, 2, 2 * NOTCH_OFFSET, 2 * HALF_LENGTH))
pad = s3d.box("Raised pad", 2 * HALF_WIDTH, 2 * RAISED_HALF_LENGTH, RAISED_HEIGHT)
pad = s3d.at(pad, z=BASE_THICKNESS)
s3d.fillet(pad, EDGE_ROUND, edges="all")