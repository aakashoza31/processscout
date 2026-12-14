import sand3d as s3d

OUTER_HALF_X = 55
OUTER_HALF_Y = 33
INNER_HALF_X = 45
INNER_HALF_Y = 30
HEIGHT = 58
BASE_OFFSET = 25
FLOOR_THICKNESS = HEIGHT - 55
CORNER_RADIUS = 7

body = s3d.extrude("Open box", s3d.rect(2 * OUTER_HALF_X, 2 * OUTER_HALF_Y, r=CORNER_RADIUS), HEIGHT)
s3d.pocket(body, s3d.rect(2 * INNER_HALF_X, 2 * INNER_HALF_Y), depth=HEIGHT - FLOOR_THICKNESS, on=body.face("top"))
s3d.at(body, z=BASE_OFFSET)
