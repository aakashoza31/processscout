import sand3d as s3d
import math

BASE_LENGTH = 100.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 8.0
MARGIN = 10.0
HOLE_DIAMETER = 6.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 20.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 5.0
CHAMFER_DIST = 0.5

plate = s3d.box("parametric plate", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.pocket(plate, s3d.rect(BASE_LENGTH - 2 * MARGIN, BASE_WIDTH - 2 * MARGIN), depth=BASE_THICKNESS)
rib_center_y = BASE_WIDTH / 2 - MARGIN - RIB_WIDTH / 2
rib = s3d.box("rib", RIB_WIDTH, BASE_LENGTH - 2 * MARGIN, RIB_HEIGHT)
rib_positive = s3d.at(s3d.copy(rib), y=rib_center_y, z=-RIB_HEIGHT)
rib_negative = s3d.at(rib, y=-rib_center_y, z=-RIB_HEIGHT)
s3d.join(plate, rib_positive, rib_negative)
s3d.chamfer(plate, CHAMFER_DIST, angle=1.0)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(5, 4, HOLE_SPACING_X, HOLE_SPACING_Y))