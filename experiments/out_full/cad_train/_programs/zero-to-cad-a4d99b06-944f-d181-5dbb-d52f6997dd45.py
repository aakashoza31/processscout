import sand3d as s3d
import math

OUTER_RADIUS = 40.0
INNER_RADIUS = 20.0
FLANGE_THICKNESS = 10.0
FILLET_RADIUS = 2.0
RIB_WIDTH = 5.0
RIB_LENGTH = 12.0
RIB_HEIGHT = 8.0
HOLE_DIAMETER = 4.0
HOLE_COUNT = 6
HOLE_SETBACK = 5.0

part = s3d.extrude("Part", s3d.circle(OUTER_RADIUS * 2), FLANGE_THICKNESS)
s3d.hole(part, INNER_RADIUS * 2)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), x=INNER_RADIUS + RIB_WIDTH / 2, z=FLANGE_THICKNESS)
s3d.join(part, rib)
s3d.fillet(part, FILLET_RADIUS, edges="side")
s3d.hole(part, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, OUTER_RADIUS - HOLE_SETBACK))