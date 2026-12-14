import sand3d as s3d
import math

OUTER_DIAMETER = 25.4
INNER_DIAMETER = 19.05
BASE_DEPTH = 12.7
FLANGE_DEPTH = 2.54

body = s3d.cylinder("body", OUTER_DIAMETER, BASE_DEPTH)
flange = s3d.at(s3d.extrude("flange", s3d.polygon(6, OUTER_DIAMETER / math.cos(math.pi / 6)), FLANGE_DEPTH), z=BASE_DEPTH, rz=30)
s3d.hole(body, INNER_DIAMETER)
s3d.hole(flange, INNER_DIAMETER)
