import sand3d as s3d

WIDTH = 44.3
HEIGHT = 53.5
DEPTH = 21.3
CORNER_RADIUS = 11.39
CAP_RADIUS = 9.3
RECESS_WIDTH = 6.7
RECESS_HEIGHT = 1.5
RECESS_DEPTH = 6.7
RECESS_Z = 10.65

body = s3d.extrude("Body", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), DEPTH)
s3d.fillet(body, CAP_RADIUS, edges="top bottom")
side = s3d.Frame(origin=(0, -HEIGHT / 2, RECESS_Z), normal=(0, -1, 0), up=(0, 0, 1))
s3d.pocket(body, s3d.rect(RECESS_WIDTH, RECESS_HEIGHT), depth=RECESS_DEPTH, on=side)