import sand3d as s3d

BASE_RADIUS = 9
MIDDLE_RADIUS = 6
TOP_RADIUS = 3.925
BASE_HEIGHT = 3.35
MIDDLE_HEIGHT = 1
TOP_HEIGHT = 2

base = s3d.cylinder("base", 2 * BASE_RADIUS, BASE_HEIGHT)
middle = s3d.at(s3d.cylinder("middle", 2 * MIDDLE_RADIUS, MIDDLE_HEIGHT), z=BASE_HEIGHT)
top = s3d.at(s3d.cylinder("top", 2 * TOP_RADIUS, TOP_HEIGHT), z=BASE_HEIGHT + MIDDLE_HEIGHT)
s3d.join(base, middle, top)