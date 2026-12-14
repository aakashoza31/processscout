import sand3d as s3d
import math

BASE_WIDTH = 40.0
BASE_LENGTH = 40.0
BASE_THICKNESS = 8.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
RIB_OFFSET = 15.0
HOLE_DIAMETER = 5.0
CSK_DIAMETER = 9.0
CSK_ANGLE = 90.0
CHAMFER_DISTANCE = 0.8
FILLET_RADIUS = 1.0
PATTERN_RADIUS = 12.0
PATTERN_COUNT = 6

plate = s3d.box("base", BASE_WIDTH, BASE_LENGTH, BASE_THICKNESS)
rib = s3d.box("rib", RIB_WIDTH, BASE_LENGTH, RIB_HEIGHT)
rib_x1 = s3d.at(s3d.copy(rib), x=-RIB_OFFSET, z=BASE_THICKNESS)
rib_x2 = s3d.at(s3d.copy(rib), x=RIB_OFFSET, z=BASE_THICKNESS)
rib_y1 = s3d.at(s3d.copy(rib), y=-RIB_OFFSET, z=BASE_THICKNESS)
rib_y2 = s3d.at(rib, y=RIB_OFFSET, z=BASE_THICKNESS)
plate = s3d.join(plate, rib_x1, rib_x2, rib_y1, rib_y2)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="bottom")
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(PATTERN_COUNT, PATTERN_RADIUS), csk=(CSK_DIAMETER, CSK_ANGLE))
s3d.fillet(plate, FILLET_RADIUS, edges="top")