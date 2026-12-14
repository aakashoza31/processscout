import sand3d as s3d

LARGE_RADIUS = 3
LARGE_LENGTH = 51
SMALL_RADIUS = 2
SMALL_LENGTH = 25

large = s3d.cylinder("large", LARGE_RADIUS * 2, LARGE_LENGTH)
small = s3d.at(s3d.cylinder("small", SMALL_RADIUS * 2, SMALL_LENGTH), z=-SMALL_LENGTH)
s3d.join(large, small)
