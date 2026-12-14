import sand3d as s3d

OUTER_RADIUS = 13
INNER_RADIUS = 11.5
FLANGE_THICKNESS = 4
WALL_HEIGHT = 6
SEGMENTS = 128

body = s3d.extrude("Flanged cup", s3d.circle(2 * OUTER_RADIUS), FLANGE_THICKNESS + WALL_HEIGHT)
s3d.pocket(body, s3d.circle(2 * INNER_RADIUS), depth=WALL_HEIGHT, on=body.face("top"))