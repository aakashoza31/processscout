import sand3d as s3d

BASE_RADIUS = 4.0
MIDDLE_RADIUS = 4.0
TOP_RADIUS = 1.2
BASE_HEIGHT = 25.0
MIDDLE_HEIGHT = 175.0

base = s3d.circle(BASE_RADIUS * 2)
middle = s3d.at(s3d.circle(MIDDLE_RADIUS * 2), z=BASE_HEIGHT)
top = s3d.at(s3d.circle(TOP_RADIUS * 2), z=BASE_HEIGHT + MIDDLE_HEIGHT)
shaft = s3d.loft("LoftSolid", base, middle, top)
s3d.transform(shaft, z=0)