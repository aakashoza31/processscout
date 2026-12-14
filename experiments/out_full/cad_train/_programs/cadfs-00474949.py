import sand3d as s3d

LARGE_RADIUS = 12.7
SMALL_RADIUS = LARGE_RADIUS / 2
LARGE_DEPTH = 25.4
SMALL_DEPTH = LARGE_DEPTH

large = s3d.cylinder("large", 2 * LARGE_RADIUS, LARGE_DEPTH)
small = s3d.at(s3d.cylinder("small", 2 * SMALL_RADIUS, SMALL_DEPTH), z=LARGE_DEPTH)
s3d.join(large, small)