import sand3d as s3d

RADIUS = 10.05
DEPTH = 75
SEGMENT_COUNT = 64
BASE_Z = 0
CENTER_Z = BASE_Z + DEPTH / 2

body = s3d.cylinder("body", RADIUS * 2, DEPTH)
s3d.at(body, z=BASE_Z)
