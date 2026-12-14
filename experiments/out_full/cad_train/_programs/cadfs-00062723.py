import sand3d as s3d

PLATE_WIDTH = 30.0
PLATE_HEIGHT = 40.0
BASE_DEPTH = 3.0
RAISED_WIDTH = 25.0
RAISED_HEIGHT = 35.0
RAISED_DEPTH = 3.0
EDGE_RADIUS = 1.0
HOLE_RADIUS = 1.5
HOLE_X = 11.43
HOLE_Y = 17.56

base = s3d.extrude("base", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), BASE_DEPTH)
s3d.fillet(base, EDGE_RADIUS, edges="side")
raised = s3d.extrude("raised panel", s3d.rect(RAISED_WIDTH, RAISED_HEIGHT), RAISED_DEPTH)
s3d.fillet(raised, EDGE_RADIUS, edges="top")
raised = s3d.at(raised, z=BASE_DEPTH)
s3d.join(base, raised)
s3d.hole(base, HOLE_RADIUS * 2, on=(HOLE_X, HOLE_Y))