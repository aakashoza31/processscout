import sand3d as s3d

BASE_X0 = -10.22
BASE_X1 = 29.78
BASE_Y0 = -21.75
BASE_Y1 = 18.25
UPPER_WIDTH = 20.0
UPPER_HEIGHT = 20.0
LOWER_WIDTH = 20.0
LOWER_HEIGHT = 20.0
DEPTH = 25.4

profile = [
    (-30, -30),
    (30, -30),
    (30, 10),
    (10, 10),
    (10, 30),
    (-10, 30),
    (-10, 10),
    (-10, -10),
    (-30, -10),
]
part = s3d.extrude("extruded_profile", s3d.poly(profile), DEPTH)