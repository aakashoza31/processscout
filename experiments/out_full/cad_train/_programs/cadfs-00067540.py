import sand3d as s3d
import math

BODY_RADIUS = 20.955
BODY_DEPTH = 25.4
FLANGE_RADIUS = 25.4
FLANGE_DEPTH = 3.175
BOLT_CIRCLE_RADIUS = 7.9375
BOLT_HOLE_RADIUS = 0.794
BOLT_COUNT = 8
BOLT_PHASE_X = 4.63
BOLT_PHASE_Y = 6.45
CENTER_HOLE_RADIUS = 1.27
SIDE_HOLE_RADIUS = 2.04
SIDE_HOLE_Y = -18.19
SIDE_HOLE_Z = 5.69

body = s3d.cylinder("body", BODY_RADIUS * 2, BODY_DEPTH)
flange = s3d.cylinder("flange", FLANGE_RADIUS * 2, FLANGE_DEPTH)
body = s3d.join(body, flange)
s3d.hole(body, CENTER_HOLE_RADIUS * 2)
s3d.hole(body, BOLT_HOLE_RADIUS * 2, depth=FLANGE_DEPTH, on=s3d.ring(BOLT_COUNT, BOLT_CIRCLE_RADIUS, start=math.degrees(math.atan2(BOLT_PHASE_Y, BOLT_PHASE_X))).move(z=FLANGE_DEPTH))
SIDE_CUTTER_LENGTH = BODY_RADIUS * 2 + FLANGE_RADIUS
side_bore = s3d.at(s3d.cylinder("side bore", SIDE_HOLE_RADIUS * 2, SIDE_CUTTER_LENGTH), x=-SIDE_CUTTER_LENGTH / 2, y=SIDE_HOLE_Y, z=SIDE_HOLE_Z, ry=90)
s3d.cut(body, side_bore)