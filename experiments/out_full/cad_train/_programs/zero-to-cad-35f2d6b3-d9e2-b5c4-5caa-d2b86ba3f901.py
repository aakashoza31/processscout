import sand3d as s3d

OUTER_D = 60
INNER_D = 40
HEIGHT = 35
FLOOR = 7

body = s3d.cylinder("body", OUTER_D, HEIGHT)
s3d.pocket(body, s3d.circle(INNER_D), depth=HEIGHT - FLOOR, on=body.face("top"))
