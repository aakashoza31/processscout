import sand3d as s3d

BASE_RADIUS = 15.5
MIDDLE_RADIUS = 10.66
TOP_RADIUS = 7.66
BASE_HEIGHT = 48.26
MIDDLE_HEIGHT = 30.48
TOP_HEIGHT = 20.32

base = s3d.cylinder("base", 2 * BASE_RADIUS, BASE_HEIGHT)
middle = s3d.at(s3d.cylinder("middle", 2 * MIDDLE_RADIUS, MIDDLE_HEIGHT), z=BASE_HEIGHT)
top = s3d.at(s3d.cylinder("top", 2 * TOP_RADIUS, TOP_HEIGHT), z=BASE_HEIGHT + MIDDLE_HEIGHT)
s3d.join(base, middle, top)