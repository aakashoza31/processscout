import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_THICKNESS = 8.0
CORNER_RADIUS = 3.0

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_LENGTH), BASE_THICKNESS)
s3d.fillet(base, CORNER_RADIUS, edges=["top", "bottom"])