import sand3d as s3d

BODY_HEIGHT = 25.4
BODY_WIDTH = 50.8
NOSE_X = 60.13
NOSE_Y = 9.25
BODY_DEPTH = 76.2
POCKET_LEFT = 7.93
POCKET_RIGHT = 43.76
POCKET_FLOOR = 9.51
POCKET_DEPTH = 55.88
EDGE_RADIUS = 5.08

body = s3d.extrude("Body", s3d.poly([(0, 0), (0, BODY_HEIGHT), (BODY_WIDTH, BODY_HEIGHT), (NOSE_X, NOSE_Y), (NOSE_X, 0)]), BODY_DEPTH)
cutter = s3d.extrude("Pocket cutter", s3d.poly([(POCKET_LEFT, BODY_HEIGHT), (12.84, 9.51), (POCKET_RIGHT, POCKET_FLOOR), (POCKET_RIGHT, BODY_HEIGHT)]), POCKET_DEPTH, both=True)
s3d.at(cutter, z=BODY_DEPTH / 2)
s3d.cut(body, cutter)
s3d.transform(body, x=-NOSE_X / 2, y=-BODY_HEIGHT / 2)