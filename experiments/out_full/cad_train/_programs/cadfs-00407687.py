import sand3d as s3d

MAIN_RADIUS = 44.36
MAIN_LENGTH = 114.3
LOWER_RADIUS = 34.17
LOWER_LENGTH = 10.16
MIDDLE_RADIUS = 38.13
MIDDLE_LENGTH = 12.05

middle = s3d.cylinder("middle", 2 * MIDDLE_RADIUS, MIDDLE_LENGTH)
lower = s3d.at(s3d.cylinder("lower", 2 * LOWER_RADIUS, LOWER_LENGTH), z=MIDDLE_LENGTH)
main = s3d.at(s3d.cylinder("main", 2 * MAIN_RADIUS, MAIN_LENGTH), z=MIDDLE_LENGTH + LOWER_LENGTH)
s3d.join(middle, lower, main)