import sand3d as s3d

SIDE = 6.5
DEPTH = SIDE
HOLE_DIAMETER = 2.0
RELIEF_DEPTH = 0.2

body = s3d.box("Body", SIDE, SIDE, DEPTH)
s3d.hole(body, HOLE_DIAMETER)

for start, end in [(0.3, 0.45), (1.0, 2.6), (3.1, 4.7), (5.2, 5.5)]:
    width = end - start
    # The source's X-face bands follow its negative-Y coordinates.
    y_center = SIDE / 2 - (start + end) / 2
    cutter = s3d.box("X relief", RELIEF_DEPTH, width, DEPTH)
    s3d.cut(body, s3d.at(cutter, x=SIDE/2-RELIEF_DEPTH/2, y=y_center))
    cutter = s3d.box("X relief", RELIEF_DEPTH, width, DEPTH)
    s3d.cut(body, s3d.at(cutter, x=-SIDE/2+RELIEF_DEPTH/2, y=y_center))

    x_center = (start + end) / 2 - SIDE / 2
    cutter = s3d.box("Y relief", width, RELIEF_DEPTH, DEPTH)
    s3d.cut(body, s3d.at(cutter, x=x_center, y=SIDE/2-RELIEF_DEPTH/2))
    cutter = s3d.box("Y relief", width, RELIEF_DEPTH, DEPTH)
    s3d.cut(body, s3d.at(cutter, x=x_center, y=-SIDE/2+RELIEF_DEPTH/2))