import sand3d as s3d
import math

OUTER_RADIUS = 30.0
INNER_RADIUS = 15.0
SPACER_HEIGHT = 40.0
COUNTERBORE_DIAMETER = 20.0
COUNTERBORE_DEPTH = 10.0
RIB_DEPTH = 5.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 30.0
RIB_COUNT = 6
CHAMFER_DIST = 1.0
RIB_OVERLAP = 0.5

spacer = s3d.at(s3d.cylinder("Spacer", 2 * OUTER_RADIUS, SPACER_HEIGHT), z=SPACER_HEIGHT / 4)
s3d.hole(spacer, 2 * INNER_RADIUS)
s3d.chamfer(spacer, CHAMFER_DIST, edges="top", angle=45)
rib_center_x = OUTER_RADIUS - RIB_OVERLAP + RIB_DEPTH / 2
rib = s3d.box("Rib", RIB_DEPTH, RIB_WIDTH, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_center_x), z=0)
s3d.join(spacer, ribs)