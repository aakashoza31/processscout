import sand3d as s3d
import math

WIDTH = 150.0
DEPTH = 70.0
CORNER_RADIUS = 20.0
HEIGHT = 50.0
DRAFT_ANGLE = 17.0
EDGE_ROUND = 1.0
BASE_Z = 25.0
POCKET_DIAMETER = 50.0
POCKET_DEPTH = 2.0
POCKET_Y = -20.01
POCKET_X_OFFSET = 37.5

inset = HEIGHT * math.tan(math.radians(DRAFT_ANGLE))
body = s3d.extrude("Drafted rounded housing", s3d.rect(WIDTH, DEPTH, r=CORNER_RADIUS), HEIGHT, taper=DRAFT_ANGLE)
body = s3d.at(body, z=BASE_Z)
s3d.chamfer(body, EDGE_ROUND, edges="top bottom", angle=30.0)
s3d.pocket(body, s3d.circle(POCKET_DIAMETER), depth=POCKET_DEPTH, on=s3d.Frame((-POCKET_X_OFFSET, POCKET_Y, BASE_Z)))
s3d.pocket(body, s3d.circle(POCKET_DIAMETER), depth=POCKET_DEPTH, on=s3d.Frame((POCKET_X_OFFSET, POCKET_Y, BASE_Z)))