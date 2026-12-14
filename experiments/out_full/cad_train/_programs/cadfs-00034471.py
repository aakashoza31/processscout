import sand3d as s3d

RADIUS = 25.4
DEPTH = 228625.4
SEGMENT_COUNT = 128

shape = s3d.cylinder("ExtrudedCircle", RADIUS * 2, DEPTH)
shape = s3d.at(shape, rx=90, rz=90, x=DEPTH / 2, z=RADIUS)