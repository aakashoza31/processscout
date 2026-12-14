import sand3d as s3d

LENGTH = 40
RADIUS = 3.15
CHAMFER_WIDTH = 3
GROOVE_WIDTH = 2.03 - (-1.55)
GROOVE_LENGTH = 20
GROOVE_OFFSET = 25

body = s3d.at(s3d.cylinder("Part", RADIUS * 2, LENGTH), x=-LENGTH / 2, y=0, z=RADIUS, ry=90)
s3d.chamfer(body, CHAMFER_WIDTH, edges="all", angle=30)
cutter = s3d.at(s3d.box("groove cutter", GROOVE_LENGTH, GROOVE_WIDTH, RADIUS * 2), x=-GROOVE_OFFSET + GROOVE_LENGTH / 2, y=0, z=RADIUS)
s3d.cut(body, cutter)
s3d.soften(body, 0, angle=30)