import sand3d as s3d

WIDTH = 75
HEIGHT = 160
DEPTH = 75
OFFSET = 25
CORNER_RADIUS = 10
CUT_RADIUS = 21.34
CUT_HEIGHT = 43.66

body = s3d.extrude("Body", s3d.rect(WIDTH, DEPTH), HEIGHT)
body = s3d.fillet(body, CORNER_RADIUS, edges="all")
s3d.hole(body, CUT_RADIUS * 2, on=s3d.Frame((0, 0, HEIGHT / 2 + CUT_HEIGHT), normal=(0, 1, 0)))