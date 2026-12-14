import sand3d as s3d
import math

BOX_LENGTH = 10
BOX_WIDTH = 10
BOX_HEIGHT = 2
HOLE_DIAMETER = 2
COUNTERSINK_DIAMETER = 4
COUNTERSINK_ANGLE = 0.5
HOLE_DEPTH = 5

plate = s3d.box("countersunk_plate", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, csk=(COUNTERSINK_DIAMETER, math.degrees(COUNTERSINK_ANGLE)), on=plate.face("top"))