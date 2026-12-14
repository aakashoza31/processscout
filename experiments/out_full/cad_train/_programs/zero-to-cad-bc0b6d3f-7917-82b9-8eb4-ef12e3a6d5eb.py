import sand3d as s3d

WIDTH = 70.0
DEPTH = 30.0
HEIGHT = 8.0
WALL = 2.0
CHAMFER = 0.5
DOVETAIL_HEIGHT = 4.0
DOVETAIL_TOP = 1.0

body = s3d.extrude("Body", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER), HEIGHT)
profile = s3d.poly([(WALL / 2, 0), (WALL / 2 + WALL, 0), (WALL / 2 + WALL - (WALL - DOVETAIL_TOP) / 2, DOVETAIL_HEIGHT), (WALL / 2 + (WALL - DOVETAIL_TOP) / 2, DOVETAIL_HEIGHT)])
cutter = s3d.extrude("Dovetail cutter", profile, WIDTH + 2 * (CHAMFER + 1.0), on=s3d.Frame((-WIDTH / 2 - CHAMFER - 1.0, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.cut(body, cutter)