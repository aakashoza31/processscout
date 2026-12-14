import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
OUTER_THICKNESS = 10.0
HUB_DIAMETER = 30.0
HUB_THICKNESS = 6.0
FILLET_RADIUS = 0.5
RECESS_DEPTH = 2.0
RECESS_WIDTH = 2.0
RIB_DIAMETER = 15.0
RIB_HEIGHT = 4.0

part = s3d.cylinder("Part", OUTER_DIAMETER, OUTER_THICKNESS)
s3d.hole(part, HUB_DIAMETER, depth=OUTER_THICKNESS - HUB_THICKNESS)
s3d.fillet(part, FILLET_RADIUS, edges="all")
rib = s3d.at(s3d.cylinder("Rib", RIB_DIAMETER, RIB_HEIGHT), z=HUB_THICKNESS)
s3d.join(part, rib)
groove = s3d.at(s3d.cylinder("Groove cutter", OUTER_DIAMETER - 2 * RECESS_DEPTH, RECESS_WIDTH + 2 * FILLET_RADIUS), z=OUTER_THICKNESS - RECESS_WIDTH)
s3d.cut(part, groove)