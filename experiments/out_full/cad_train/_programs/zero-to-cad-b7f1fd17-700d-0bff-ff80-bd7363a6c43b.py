import sand3d as s3d

BASE_WIDTH = 20
BASE_DEPTH = 20
BASE_HEIGHT = 5
HOLE_DIAMETER = 3
HOLE_EXTRUSION = -3

base = s3d.box("result", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
s3d.hole(base, HOLE_DIAMETER, on=(0, 0), depth=abs(HOLE_EXTRUSION))