import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 15.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 5.0
HOLE_SPACING = 15.0
EDGE_CHAMFER = 1.0

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=EDGE_CHAMFER), BASE_THICKNESS)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(3, 1, HOLE_SPACING, on=base.face("+X").move(y=BASE_THICKNESS / 2)))