import sand3d as s3d
import math

BASE_RADIUS = 5.78
RAISED_RADIUS = 3.95
BUMP_RADIUS = 0.16
BASE_HEIGHT = 1
RAISED_HEIGHT = 2
EDGE_FILLET = 0.1

base = s3d.cylinder("base", BASE_RADIUS * 2, BASE_HEIGHT)
s3d.fillet(base, EDGE_FILLET, edges=["top", "bottom"])
raised = s3d.at(s3d.cylinder("raised", RAISED_RADIUS * 2, RAISED_HEIGHT), z=BASE_HEIGHT)
bumps = s3d.at(s3d.cylinder("bump", BUMP_RADIUS * 2, RAISED_HEIGHT), on=s3d.ring(8, RAISED_RADIUS))
s3d.join(raised, bumps)
s3d.join(base, raised)