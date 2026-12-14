import sand3d as s3d

OUTER_RADIUS = 30.0
BASE_HEIGHT = 10.0
PROTRUSION_HEIGHT = 12.0
CUP_RADIUS = 15.0
CUP_DEPTH = 3.0

body = s3d.at(s3d.extrude("knob_body", s3d.circle(2 * OUTER_RADIUS), PROTRUSION_HEIGHT), y=PROTRUSION_HEIGHT / 2, z=OUTER_RADIUS, rx=90)
s3d.hole(body, 2 * CUP_RADIUS, on=(OUTER_RADIUS - CUP_DEPTH, 0), depth=14)