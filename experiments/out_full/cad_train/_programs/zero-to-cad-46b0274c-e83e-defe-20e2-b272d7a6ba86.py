import sand3d as s3d

BASE_SIDE = 80
BASE_HEIGHT = 15
FILLET_RADIUS = 2

base = s3d.extrude("Triangle", s3d.poly([(30, 0), (-30, 34.64), (-30, -34.64)]), BASE_HEIGHT)
s3d.fillet(base, FILLET_RADIUS, edges="top bottom")