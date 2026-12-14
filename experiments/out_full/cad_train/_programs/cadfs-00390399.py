import sand3d as s3d

BASE_RADIUS = 4.5
OUTER_RADIUS = 7.5
INNER_RADIUS = 6.75
BASE_HEIGHT = 2.0
UPPER_HEIGHT = 4.0
FLOOR_HEIGHT = BASE_HEIGHT + UPPER_HEIGHT - 2.0
TOTAL_HEIGHT = BASE_HEIGHT + UPPER_HEIGHT

base = s3d.cylinder("base", BASE_RADIUS * 2, BASE_HEIGHT)
upper = s3d.at(s3d.cylinder("upper", OUTER_RADIUS * 2, UPPER_HEIGHT), z=BASE_HEIGHT)
s3d.pocket(upper, s3d.circle(INNER_RADIUS * 2), depth=TOTAL_HEIGHT - FLOOR_HEIGHT, on=upper.face("top"))
tray = s3d.join(base, upper)