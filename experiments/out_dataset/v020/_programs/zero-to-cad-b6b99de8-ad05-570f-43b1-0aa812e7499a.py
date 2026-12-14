import sand3d as s3d

OUTER_WIDTH = 80
OUTER_DEPTH = 60
BASE_THICKNESS = 10
CAVITY_WIDTH = 60
CAVITY_DEPTH = 40

part = s3d.extrude("part", s3d.poly([(30, 0), (80, 0), (80, 60), (0, 60), (0, 20), (30, 20)]), BASE_THICKNESS)
s3d.at(part, x=-40, y=-30)