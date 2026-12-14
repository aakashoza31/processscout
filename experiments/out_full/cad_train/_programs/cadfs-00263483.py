import sand3d as s3d

BASE_WIDTH = 6.35
BASE_DEPTH = 6.35
BASE_HEIGHT = 3.81
SHAFT_RADIUS = 2.39
SHAFT_HEIGHT = 25.4
TOP_PROFILE_HEIGHT = 3.48
TOP_RADIUS = 4.55
TOP_LOWER_RADIUS = 3.0
TOP_LOWER_HEIGHT = 0.8
FLUTE_RADIUS = 0.223
FLUTE_COUNT = 10
FLUTE_CIRCLE_RADIUS = 2.51

base = s3d.box("base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
shaft = s3d.at(s3d.cylinder("shaft", SHAFT_RADIUS * 2, SHAFT_HEIGHT), z=BASE_HEIGHT)
collar = s3d.at(s3d.cylinder("collar", TOP_LOWER_RADIUS * 2, TOP_LOWER_HEIGHT), z=BASE_HEIGHT + SHAFT_HEIGHT)
cap = s3d.at(s3d.cylinder("cap", TOP_RADIUS * 2, TOP_PROFILE_HEIGHT), z=BASE_HEIGHT + SHAFT_HEIGHT + TOP_LOWER_HEIGHT)
s3d.join(base, shaft, collar, cap)
flutes = s3d.cylinder("flutes", FLUTE_RADIUS * 2, SHAFT_HEIGHT)
flutes = s3d.at(flutes, on=s3d.ring(FLUTE_COUNT, FLUTE_CIRCLE_RADIUS), z=BASE_HEIGHT)
s3d.cut(base, flutes)