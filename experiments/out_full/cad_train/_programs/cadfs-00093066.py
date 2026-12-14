import sand3d as s3d

X_OFFSET = 0.162
Y_OFFSET = 0.0578
WIDTH = 1200
RIGHT_HEIGHT = 880
LEFT_HEIGHT = 1050
DEPTH = 3300

profile = s3d.poly([
    (0, 0),
    (WIDTH, 0),
    (WIDTH, RIGHT_HEIGHT),
    (0, LEFT_HEIGHT),
])
shape = s3d.extrude("ExtrudedProfile", profile, DEPTH)
s3d.at(shape, x=-WIDTH / 2, y=-LEFT_HEIGHT / 2)