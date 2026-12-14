import sand3d as s3d

LARGE_RADIUS = 12.5
SMALL_RADIUS = 7.5
LARGE_LENGTH = 10
SMALL_LENGTH = 2

body = s3d.cylinder("SteppedCylinder", 2 * LARGE_RADIUS, LARGE_LENGTH)
neck = s3d.at(s3d.cylinder("neck", 2 * SMALL_RADIUS, SMALL_LENGTH), z=LARGE_LENGTH)
s3d.join(body, neck)