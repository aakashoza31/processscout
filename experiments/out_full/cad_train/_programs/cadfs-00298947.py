import sand3d as s3d

LARGE_RADIUS = 9.525
SMALL_RADIUS = 6.35
LARGE_LENGTH = 88.9
SMALL_LENGTH = 177.8

large = s3d.cylinder("large section", 2 * LARGE_RADIUS, LARGE_LENGTH)
small = s3d.at(s3d.cylinder("small section", 2 * SMALL_RADIUS, SMALL_LENGTH), z=LARGE_LENGTH)
s3d.join(large, small)