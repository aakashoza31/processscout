import sand3d as s3d
import math

HEX_CIRCUM_DIA = 80.0
PLATE_THICKNESS = 8.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 5.0
HOLE_COUNT = 6
HOLE_RADIUS = 30.0
CHAMFER_SIZE = 1.0

plate = s3d.extrude("plate", s3d.polygon(6, HEX_CIRCUM_DIA), PLATE_THICKNESS)
rib = s3d.at(s3d.extrude("rib", s3d.polygon(6, HEX_CIRCUM_DIA - 2 * RIB_WIDTH), RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, rib)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(HOLE_COUNT, HOLE_RADIUS).move(z=PLATE_THICKNESS + RIB_HEIGHT))