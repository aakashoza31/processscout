import sand3d as s3d

LARGE_RADIUS = 2.1
SMALL_RADIUS = 1.8
LARGE_DEPTH = 10.0
SMALL_DEPTH = 6.5

small = s3d.cylinder("small", SMALL_RADIUS * 2, SMALL_DEPTH)
large = s3d.at(s3d.cylinder("large", LARGE_RADIUS * 2, LARGE_DEPTH), z=SMALL_DEPTH)
s3d.join(small, large)