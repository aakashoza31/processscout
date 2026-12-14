import sand3d as s3d

BASE_WIDTH = 25.4
BASE_DEPTH = 6.35
BASE_HEIGHT = 38.1
MIDDLE_DEPTH = 25.4
MIDDLE_HEIGHT = 12.7
UPPER_Y = 19.685
UPPER_X = 7.62
UPPER_INNER_X = 16.93
UPPER_HEIGHT = 12.7

# Profiles are source vertices shifted by half the 25.4 mm overall width and depth.
MIDDLE_PROFILE = [(12.7, -6.35), (-12.7, -6.35), (-12.7, 12.7)]
UPPER_PROFILE = [(-12.7, -6.35), (-12.7, UPPER_Y - 12.7), (UPPER_X - 12.7, UPPER_Y - 12.7), (UPPER_INNER_X - 12.7, MIDDLE_DEPTH / 2 - 12.7), (UPPER_INNER_X - 12.7, -6.35)]

base = s3d.at(s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_DEPTH), BASE_HEIGHT), y=BASE_DEPTH / 2 - MIDDLE_DEPTH / 2)
middle = s3d.extrude("middle", s3d.poly(MIDDLE_PROFILE), MIDDLE_HEIGHT)
upper = s3d.at(s3d.extrude("upper", s3d.poly(UPPER_PROFILE), UPPER_HEIGHT), z=MIDDLE_HEIGHT)
s3d.join(base, middle, upper)