import sand3d as s3d

RADIUS = 10
LOFT_HEIGHT = 20
RECT_WIDTH = 8
RECT_HEIGHT = 8

base = s3d.at(s3d.circle(RADIUS * 2), z=0)
top = s3d.at(s3d.rect(RECT_WIDTH, RECT_HEIGHT), z=LOFT_HEIGHT)
loft = s3d.loft("loft", base, top)