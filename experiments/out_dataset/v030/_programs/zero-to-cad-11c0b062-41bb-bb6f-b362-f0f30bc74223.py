import sand3d as s3d

BASE_WIDTH = 60.0
BASE_DEPTH = 30.0
BASE_HEIGHT = 6.0
HOLE_DIAMETER = 5.0
FILLET_RADIUS = 1.0

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_DEPTH), BASE_HEIGHT)
s3d.hole(base, HOLE_DIAMETER)
s3d.fillet(base, FILLET_RADIUS, edges="top")