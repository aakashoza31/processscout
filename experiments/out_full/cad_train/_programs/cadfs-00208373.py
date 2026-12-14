import sand3d as s3d

LARGE_RADIUS = 10
LARGE_DEPTH = 60
SMALL_RADIUS = 6
SMALL_DEPTH = 12

large_body = s3d.at(s3d.cylinder("large_body", 2 * LARGE_RADIUS, LARGE_DEPTH), z=SMALL_DEPTH)
small_extension = s3d.cylinder("small_extension", 2 * SMALL_RADIUS, SMALL_DEPTH)
s3d.join(large_body, small_extension)