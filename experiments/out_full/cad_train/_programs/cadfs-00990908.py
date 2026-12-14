import sand3d as s3d

OUTER_SIDE = 120.0
BODY_HEIGHT = 70.0
CAVITY_SIDE = 61.0
CAVITY_CORNER_RADIUS = 5.0
CAVITY_DEPTH = 45.0
BOLT_OFFSET = 46.0
BOLT_RADIUS = 2.75

body = s3d.box("MachinedBody", OUTER_SIDE, OUTER_SIDE, BODY_HEIGHT)
cavity = s3d.extrude("Cavity", s3d.rect(CAVITY_SIDE, CAVITY_SIDE, r=CAVITY_CORNER_RADIUS), CAVITY_DEPTH)
s3d.at(cavity, z=BODY_HEIGHT - CAVITY_DEPTH)
s3d.cut(body, cavity)
s3d.hole(body, 2 * BOLT_RADIUS, on=s3d.grid(2, 2, 2 * BOLT_OFFSET, 2 * BOLT_OFFSET))