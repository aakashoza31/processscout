import sand3d as s3d

OUTER_RADIUS = 20.0
BODY_HEIGHT = 30.0
SHAFT_SPLINE_RADIUS = 8.0
SHAFT_HEIGHT = 10.0
RIB_THICKNESS = 2.0
RIB_COUNT = 6
SET_SCREW_DIAMETER = 2.0
SET_SCREW_DEPTH = 5.0
FILLET_RADIUS = 0.1
CHAMFER_DIST = 0.2

body = s3d.at(s3d.cylinder("result", OUTER_RADIUS * 2, BODY_HEIGHT), z=BODY_HEIGHT / 2)
shaft = s3d.at(s3d.cylinder("shaft", SHAFT_SPLINE_RADIUS * 2, SHAFT_HEIGHT), z=BODY_HEIGHT + SHAFT_HEIGHT * 1.5)
s3d.join(body, shaft)
ribs = s3d.at(s3d.extrude("rib", s3d.rect(1.0, RIB_THICKNESS), BODY_HEIGHT, both=True), on=s3d.ring(RIB_COUNT, SHAFT_SPLINE_RADIUS + RIB_THICKNESS / 2 + 1.0 / 2), z=BODY_HEIGHT / 2)
s3d.join(body, ribs)
screw_frame = s3d.Frame((OUTER_RADIUS - SET_SCREW_DEPTH / 2, 0, BODY_HEIGHT), normal=(1, 0, 0))
s3d.hole(body, SET_SCREW_DIAMETER, depth=SET_SCREW_DEPTH, on=screw_frame)
s3d.soften(body, FILLET_RADIUS, angle=20)
