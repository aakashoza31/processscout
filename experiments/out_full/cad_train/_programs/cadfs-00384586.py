import sand3d as s3d

WIDTH = 1625.6
HEIGHT = 1625.6
SHOULDER_X = 508
LEFT_VERTEX_Y = 863.6
DEPTH = 406.4

profile = s3d.poly([(0, 0), (WIDTH, 0), (WIDTH, HEIGHT), (SHOULDER_X, HEIGHT), (0, LEFT_VERTEX_Y)])
shape = s3d.extrude("ExtrudedProfile", profile, DEPTH)
shape = s3d.at(shape, x=-WIDTH / 2, y=-HEIGHT / 2)