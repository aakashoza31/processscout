import sand3d as s3d

HALF_WIDTH = 12.7
TOP_Y = 6.35
BOTTOM_Y = -22.86
HEIGHT = TOP_Y - BOTTOM_Y
WIDTH = 2 * HALF_WIDTH
DEPTH = 25.4
HOLE_RADIUS = 6.35
HOLE_CENTER_Z = -11.43 - BOTTOM_Y

body = s3d.extrude("Body", s3d.rect(WIDTH, DEPTH), HEIGHT)
body = s3d.hole(body, 2 * HOLE_RADIUS, on=s3d.Frame((0, 0, HOLE_CENTER_Z), normal=(0, 1, 0)))