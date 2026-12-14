import sand3d as s3d

BASE_WIDTH = 60.0
BASE_DEPTH = 30.0
BASE_THICKNESS = 10.0
BASE_CORNER_RADIUS = 2.0
PILOT_HOLE_DIAMETER = 3.0

base = s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=BASE_CORNER_RADIUS), BASE_THICKNESS)
side_frame = s3d.Frame((0, 0, BASE_THICKNESS / 2), normal=(-1, 0, 0), up=(0, 0, 1))
s3d.hole(base, PILOT_HOLE_DIAMETER, on=side_frame)