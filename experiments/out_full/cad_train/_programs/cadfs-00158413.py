import sand3d as s3d

MAIN_RADIUS = 50.8
MAIN_DEPTH = 203.2
CROSS_RADIUS = 6.35
CROSS_CENTER_HEIGHT = 165.1
CROSS_HALF_LENGTH = 127.0
BORE_RADIUS = 38.1
BORE_DEPTH = 177.8

body = s3d.cylinder("Body", 2 * MAIN_RADIUS, MAIN_DEPTH)
cross_rod = s3d.cylinder("CrossRod", 2 * CROSS_RADIUS, 2 * CROSS_HALF_LENGTH)
cross_rod = s3d.at(cross_rod, ry=90)
cross_rod = s3d.transform(cross_rod, x=-CROSS_HALF_LENGTH, z=CROSS_CENTER_HEIGHT)
s3d.join(body, cross_rod)
s3d.hole(body, 2 * BORE_RADIUS, depth=BORE_DEPTH, on=(0, 0, MAIN_DEPTH))