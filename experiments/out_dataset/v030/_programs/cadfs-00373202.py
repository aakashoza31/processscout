import sand3d as s3d

HEIGHT = 19.92
BASE_LENGTH = 19.69
UPPER_WIDTH = 7.55
SHOULDER_HEIGHT = 6.18
DEPTH = 3

profile = s3d.poly([
    (BASE_LENGTH / 2, 0),
    (BASE_LENGTH / 2, HEIGHT),
    (BASE_LENGTH / 2 - UPPER_WIDTH, HEIGHT),
    (BASE_LENGTH / 2 - UPPER_WIDTH, SHOULDER_HEIGHT),
    (-BASE_LENGTH / 2, 0),
])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)