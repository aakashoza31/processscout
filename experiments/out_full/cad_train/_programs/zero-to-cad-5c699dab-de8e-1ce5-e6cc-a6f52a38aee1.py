import sand3d as s3d

BASE_WIDTH = 80.0
BASE_LENGTH = 80.0
BASE_THICKNESS = 5.0
CHAMFER_SIZE = 2.0
TRI_BASE = 60.0
TRI_HEIGHT = 10.0
SLOT_WIDTH = 10.0
SLOT_HEIGHT = 30.0
HOLE_DIAMETER = 6.5
HOLE_RADIUS = 30.0
HOLE_DEPTH = BASE_THICKNESS + TRI_HEIGHT + 2.0

base = s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_LENGTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
triangle = s3d.at(s3d.extrude("Triangle", s3d.polygon(3, TRI_BASE), TRI_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, triangle)
s3d.pocket(base, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=TRI_HEIGHT + 2 * BASE_THICKNESS, on=base.face("top"))
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(3, HOLE_RADIUS, start=0, angle=120))