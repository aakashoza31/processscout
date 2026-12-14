import sand3d as s3d

BASE_SIZE = 80.0
BASE_THK = 6.0
LIP_WIDTH = 6.0
LIP_HEIGHT = 4.0
RIB_WIDTH = 4.0
RIB_OFFSET = 8.0
CHAMFER_DIST = 2.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 20.0

plate = s3d.extrude("result", s3d.rect(BASE_SIZE, BASE_SIZE, chamfer=CHAMFER_DIST), BASE_THK)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))