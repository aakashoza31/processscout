import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
THICKNESS = 10.0
RIB_HEIGHT = 5.0
RIB_COUNT = 8
CHAMFER_SIZE = 1.0
INNER_FILLET = 0.5
RIB_WIDTH = (math.pi * OUTER_DIAMETER) / (RIB_COUNT * 6)
base = s3d.extrude("base", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.hole(base, INNER_DIAMETER)
s3d.chamfer(base, CHAMFER_SIZE)
s3d.fillet(base, INNER_FILLET)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, THICKNESS), on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2 + RIB_HEIGHT / 2))
s3d.join(base, ribs)