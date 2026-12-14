import sand3d as s3d
import math

OUTER_RADIUS = 45.0
INNER_RADIUS = 20.0
FLANGE_THICKNESS = 10.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 4.0
HOLE_DIAMETER = 6.0
HOLE_PATTERN_RADIUS = 30.0
HOLE_COUNT = 5
OUTER_FILLET_RADIUS = 2.0
INNER_CHAMFER_DISTANCE = 1.0

flange = s3d.extrude("flange", s3d.circle(OUTER_RADIUS * 2), FLANGE_THICKNESS)
s3d.hole(flange, INNER_RADIUS * 2, depth=FLANGE_THICKNESS)
rib = s3d.extrude("rib", s3d.circle((INNER_RADIUS + RIB_WIDTH) * 2), RIB_HEIGHT)
s3d.hole(rib, INNER_RADIUS * 2, depth=RIB_HEIGHT)
s3d.fillet(rib, OUTER_FILLET_RADIUS, edges="all")
rib = s3d.at(rib, z=FLANGE_THICKNESS)
s3d.join(flange, rib)
s3d.chamfer(flange, INNER_CHAMFER_DISTANCE, edges="bottom")
s3d.hole(flange, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_PATTERN_RADIUS), depth=FLANGE_THICKNESS + RIB_HEIGHT)