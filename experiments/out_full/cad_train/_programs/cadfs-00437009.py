import sand3d as s3d

BODY_WIDTH = 600
BODY_HEIGHT = 750
BODY_DEPTH = 600
GROOVE_DEPTH = 20
GROOVE_HEIGHT = 10
GROOVE_STARTS = [210, 430, 590]

body = s3d.box("Body", BODY_WIDTH, BODY_HEIGHT, BODY_DEPTH)
cutters = []
for groove_start in GROOVE_STARTS:
    cutter = s3d.box("Groove cutter", GROOVE_DEPTH, GROOVE_HEIGHT, BODY_DEPTH)
    cutters.append(s3d.at(cutter, x=-BODY_WIDTH / 2 + GROOVE_DEPTH / 2, y=groove_start - BODY_HEIGHT / 2 + GROOVE_HEIGHT / 2))
s3d.cut(body, *cutters)