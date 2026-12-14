import sand3d as s3d

BASE_RADIUS = 7.5
MIDDLE_RADIUS = 8.2
TOP_RADIUS = 7.85
BASE_DEPTH = 30
MIDDLE_DEPTH = 15
TOP_DEPTH = 15

base = s3d.cylinder("Stepped cylindrical solid", 2 * BASE_RADIUS, BASE_DEPTH)
middle = s3d.at(s3d.cylinder("middle", 2 * MIDDLE_RADIUS, MIDDLE_DEPTH), z=BASE_DEPTH)
top = s3d.at(s3d.cylinder("top", 2 * TOP_RADIUS, TOP_DEPTH), z=BASE_DEPTH + MIDDLE_DEPTH)
s3d.join(base, middle, top)