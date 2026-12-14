import sand3d as s3d

WIDTH = 33.51
STRAIGHT_HEIGHT = 48.1
UPPER_LEFT_X = 31.22
UPPER_HEIGHT = 74.44
UPPER_RIGHT_X = 70.06
DEPTH = 25.4

profile = s3d.poly([
    (0, 0),
    (WIDTH, 0),
    (UPPER_RIGHT_X, UPPER_HEIGHT),
    (UPPER_LEFT_X, UPPER_HEIGHT),
    (WIDTH, STRAIGHT_HEIGHT),
    (0, STRAIGHT_HEIGHT),
])
solid = s3d.extrude("ExtrudedProfile", profile, DEPTH)
s3d.at(solid, x=-UPPER_RIGHT_X / 2, y=-UPPER_HEIGHT / 2)