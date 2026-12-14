import sand3d as s3d

LARGE_RADIUS = 35.39
LARGE_DEPTH = 25
SMALL_RADIUS = 13.94
SMALL_DEPTH = 50

small = s3d.cylinder("small", SMALL_RADIUS * 2, SMALL_DEPTH)
large = s3d.at(s3d.cylinder("large", LARGE_RADIUS * 2, LARGE_DEPTH), z=SMALL_DEPTH)
body = s3d.join(small, large)