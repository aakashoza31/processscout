import sand3d as s3d

SMALL_RADIUS = 12.0
LARGE_RADIUS = 30.0
KNOB_HEIGHT = 20.0
SHAFT_RADIUS = 5.0
SHAFT_HEIGHT = 8.0
SET_SCREW_RADIUS = 2.0
SET_SCREW_OFFSET = LARGE_RADIUS - 5.0
POCKET_DEPTH = 5.0
CHAMFER_DIST = 0.8
POLYGON_DIAMETER = SMALL_RADIUS

body = s3d.loft("knob_body", s3d.at(s3d.polygon(6, POLYGON_DIAMETER), z=0), s3d.at(s3d.circle(2 * LARGE_RADIUS), z=KNOB_HEIGHT))
shaft = s3d.at(s3d.cylinder("shaft", 2 * SHAFT_RADIUS, SHAFT_HEIGHT), z=KNOB_HEIGHT)
s3d.join(body, shaft)
s3d.hole(body, 2 * SET_SCREW_RADIUS, on=(SET_SCREW_OFFSET, 0, KNOB_HEIGHT), depth=POCKET_DEPTH)
s3d.chamfer(body, CHAMFER_DIST, angle=20)