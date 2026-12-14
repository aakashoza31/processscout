import sand3d as s3d

BASE_RADIUS = 30
SMALL_RADIUS = 20
LARGE_RADIUS = 37.5
BASE_DEPTH = 125
SMALL_DEPTH = 10
LARGE_DEPTH = 235
OFFSET_DISTANCE = 25

small = s3d.cylinder("small", SMALL_RADIUS * 2, BASE_DEPTH)
collar = s3d.at(s3d.cylinder("collar", BASE_RADIUS * 2, SMALL_DEPTH), z=BASE_DEPTH)
large = s3d.at(s3d.cylinder("large", LARGE_RADIUS * 2, LARGE_DEPTH), z=BASE_DEPTH + SMALL_DEPTH)
body = s3d.join(small, collar, large)