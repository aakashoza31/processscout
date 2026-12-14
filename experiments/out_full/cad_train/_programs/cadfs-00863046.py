import sand3d as s3d

BASE_RADIUS = 38.1
TOP_RADIUS = 31.75
BASE_HEIGHT = 6.858
TOP_HEIGHT = 3.556

base = s3d.cylinder("base", BASE_RADIUS * 2, BASE_HEIGHT)
top = s3d.at(s3d.cylinder("top", TOP_RADIUS * 2, TOP_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, top)