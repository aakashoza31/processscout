import sand3d as s3d

WIDTH = 127
STRAIGHT_HEIGHT = 241.3
TOP_HEIGHT = 279.4
LEFT_TOP_X = 38.1
RIGHT_TOP_X = 88.9
DEPTH = 9.525

profile = s3d.poly([
    (-WIDTH / 2, 0),
    (WIDTH / 2, 0),
    (WIDTH / 2, STRAIGHT_HEIGHT),
    (RIGHT_TOP_X - WIDTH / 2, TOP_HEIGHT),
    (LEFT_TOP_X - WIDTH / 2, TOP_HEIGHT),
    (-WIDTH / 2, STRAIGHT_HEIGHT),
])
s3d.extrude("ExtrudedProfile", profile, DEPTH)