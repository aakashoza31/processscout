import sand3d as s3d

RADIUS = 5
DEPTH = 20
OFFSET_DISTANCE = 25.4
SEGMENTS = 64

cylinder = s3d.at(s3d.cylinder("cylinder", RADIUS * 2, DEPTH), z=0)
