import sand3d as s3d

WIDTH = 50.0
HEIGHT = 50.0
LENGTH = 2000.0
CUT_WIDTH = 20.0
CUT_VERTICAL_START = 30.0
CUT_DEPTH = 25.0
ARC_RADIUS = CUT_WIDTH

bar = s3d.box("LongSquareBar", WIDTH, HEIGHT, LENGTH)
profile = s3d.poly([
    (0, -HEIGHT / 2),
    (0, -HEIGHT / 2 + CUT_WIDTH),
    (-CUT_VERTICAL_START, -HEIGHT / 2 + CUT_WIDTH),
    s3d.arc(center=(-CUT_VERTICAL_START, -HEIGHT / 2), r=ARC_RADIUS, start=90, end=180),
])
cutter = s3d.extrude("RoundedCut", profile, 2 * CUT_DEPTH)
cutter = s3d.at(cutter, x=0, y=0, z=0, ry=90)
s3d.cut(bar, cutter)