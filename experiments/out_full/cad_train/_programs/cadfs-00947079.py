import sand3d as s3d

INNER_RADIUS = 25
OUTER_RADIUS = 30
MAIN_DEPTH = 750
EXTENSION_DEPTH = 150
OFFSET_DISTANCE = 25

lower = s3d.cylinder("lower", INNER_RADIUS * 2, EXTENSION_DEPTH)
main = s3d.at(s3d.cylinder("main", OUTER_RADIUS * 2, MAIN_DEPTH), z=EXTENSION_DEPTH)
s3d.join(lower, main)