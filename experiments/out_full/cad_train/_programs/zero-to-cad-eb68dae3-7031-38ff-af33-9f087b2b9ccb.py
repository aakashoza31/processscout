import sand3d as s3d
import math

FIT_LENGTH = 80.0
OUTER_RADIUS_START = 20.0
OUTER_RADIUS_END = 10.0
INNER_RADIUS_START = 14.0
INNER_RADIUS_END = 6.0
CHAMFER_SIZE = 1.0
FLANGE_THICKNESS = 5.0
FLANGE_RADIUS = 30.0
BOLT_HOLE_DIA = 4.0
BOLT_HOLE_PITCH = 40.0

body = s3d.revolve("body", [(INNER_RADIUS_START, 0), (OUTER_RADIUS_START, 0), (OUTER_RADIUS_END, FIT_LENGTH), (INNER_RADIUS_END, FIT_LENGTH)])
flange = s3d.cylinder("flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS)
flange = s3d.at(flange, z=FIT_LENGTH)
s3d.join(flange, body)
s3d.hole(flange, BOLT_HOLE_DIA, on=s3d.ring(4, FLANGE_RADIUS - 5).move(z=FIT_LENGTH))
s3d.chamfer(flange, CHAMFER_SIZE, angle=30)