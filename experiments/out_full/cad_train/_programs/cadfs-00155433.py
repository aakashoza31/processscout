import sand3d as s3d

DIAMETER = 55.0
HEIGHT = 86.3
HOLE_DIAMETER = 11.0
HOLE_HEIGHT = HEIGHT * 0.70

body = s3d.cylinder("body", DIAMETER, HEIGHT)
side_tool = s3d.at(s3d.cylinder("cross_drill", HOLE_DIAMETER, DIAMETER), x=0, y=0, z=HOLE_HEIGHT, ry=90)
s3d.cut(body, side_tool)