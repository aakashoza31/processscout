import sand3d as s3d
import math
OUTER_DIAMETER = 80
FLANGE_THICKNESS = 12
FILLET_RADIUS = 5
RIB_HEIGHT = 2
RIB_WIDTH = 4
RIB_COUNT = 6
flange = s3d.cylinder("flange", OUTER_DIAMETER, FLANGE_THICKNESS)
s3d.fillet(flange, FILLET_RADIUS, edges=["top", "bottom"])
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, FLANGE_THICKNESS), on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2))
s3d.join(flange, ribs)