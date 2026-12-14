import sand3d as s3d

OUTER_RADIUS = 49.5
INNER_RADIUS = 44.5
FRONT_INNER_RADIUS = 45.75
FRONT_OUTER_RADIUS = 48.25
BODY_DEPTH = 70
FRONT_CUT_DEPTH = 50
WEDGE_DEPTH = 120
SEGMENTS = 96

body = s3d.cylinder("Body", OUTER_RADIUS * 2, BODY_DEPTH)
s3d.hole(body, INNER_RADIUS * 2)
recess = s3d.extrude("FrontRecess", s3d.circle(FRONT_OUTER_RADIUS * 2), FRONT_CUT_DEPTH)
s3d.hole(recess, FRONT_INNER_RADIUS * 2)
s3d.cut(body, recess)