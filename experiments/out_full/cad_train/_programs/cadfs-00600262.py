import sand3d as s3d

LENGTH = 50
WIDTH = 20
DEPTH = 50
RELIEF_WIDTH = 7
HOLE_DIAMETER = 20
HOLE_DEPTH = 20

body = s3d.box("Body", LENGTH, WIDTH, DEPTH)
s3d.cut(body,
    s3d.at(s3d.box("Left relief", RELIEF_WIDTH, WIDTH - 15, DEPTH + 2), x=-LENGTH / 2 + RELIEF_WIDTH / 2, y=15 + (WIDTH - 15) / 2 - WIDTH / 2, z=-1),
    s3d.at(s3d.box("Right relief", RELIEF_WIDTH, WIDTH - 5, DEPTH + 2), x=LENGTH / 2 - RELIEF_WIDTH / 2, y=5 + (WIDTH - 5) / 2 - WIDTH / 2, z=-1))
s3d.hole(body, HOLE_DIAMETER, on=s3d.Frame((0, WIDTH / 2 + 5 - WIDTH / 2, DEPTH)), depth=HOLE_DEPTH)