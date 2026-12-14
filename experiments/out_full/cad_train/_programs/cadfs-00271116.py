import sand3d as s3d

WIDTH = 50.8
HEIGHT = 50.8
ARC_START_X = -25.4
ARC_START_Y = 50.8
ARC_END_X = 0.0
ARC_END_Y = 25.4
ARC_MID_X = -20.24
ARC_MID_Y = 30.56
DEPTH = 50.8

profile = s3d.poly([
    (0, 0),
    (-WIDTH, 0),
    (-WIDTH, HEIGHT),
    (ARC_START_X, ARC_START_Y),
    s3d.arc(through=(ARC_MID_X, ARC_MID_Y), to=(ARC_END_X, ARC_END_Y)),
])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)
s3d.at(part, x=WIDTH / 2, y=-HEIGHT / 2)