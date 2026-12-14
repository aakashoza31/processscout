import sand3d as s3d

INNER_RADIUS = 2.286
OUTER_RADIUS = 3.08
SHAFT_HEIGHT = 38.1
FLANGE_HEIGHT = 6.35
SEGMENT_COUNT = 96

body = s3d.extrude("ParametricSteppedCylinder", s3d.circle(2 * OUTER_RADIUS), FLANGE_HEIGHT)
shaft = s3d.extrude("shaft", s3d.circle(2 * INNER_RADIUS), SHAFT_HEIGHT - FLANGE_HEIGHT)
shaft = s3d.at(shaft, z=FLANGE_HEIGHT)
s3d.join(body, shaft)