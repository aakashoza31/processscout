import sand3d as s3d

LEFT_X = 41.91
RIGHT_X = 75.81
WIDTH = RIGHT_X - LEFT_X
HEIGHT = 51.72
DEPTH = 23.0
ARCH_DIAMETER = 23.0
CUT_DEPTH = 25.4

body = s3d.box("Body", WIDTH, DEPTH, HEIGHT)
arch = s3d.at(s3d.cylinder("ArchCut", ARCH_DIAMETER, DEPTH + 2.0), x=-WIDTH / 2 + ARCH_DIAMETER / 2, rx=90)
s3d.cut(body, arch)
triangle_center = WIDTH / 2 - ARCH_DIAMETER / 2
triangle = s3d.extrude("AngularCut", s3d.poly([(triangle_center - ARCH_DIAMETER / 2, 0), (triangle_center + ARCH_DIAMETER / 2, 0), (triangle_center, ARCH_DIAMETER)]), CUT_DEPTH)
triangle = s3d.at(triangle, y=-DEPTH / 2 + CUT_DEPTH, rx=90)
s3d.cut(body, triangle)