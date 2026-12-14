import sand3d as s3d

FIRST_RADIUS = 3.3
MIDDLE_RADIUS = 2.24
LAST_RADIUS = 3.35
FIRST_DEPTH = 3.81
MIDDLE_DEPTH = 12.7
LAST_DEPTH = 3.81

first = s3d.cylinder("first", FIRST_RADIUS * 2, FIRST_DEPTH)
middle = s3d.at(s3d.cylinder("middle", MIDDLE_RADIUS * 2, MIDDLE_DEPTH), z=FIRST_DEPTH)
last = s3d.at(s3d.cylinder("last", LAST_RADIUS * 2, LAST_DEPTH), z=FIRST_DEPTH + MIDDLE_DEPTH)
s3d.join(first, middle, last)