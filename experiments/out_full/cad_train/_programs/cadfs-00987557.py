import sand3d as s3d

RADIUS = 7.55
EXTRUDE_DEPTH = 12.7
OFFSET_DISTANCE = 25.4
SEGMENT_COUNT = 64

cylinder = s3d.cylinder("cylinder", RADIUS * 2, EXTRUDE_DEPTH)
s3d.at(cylinder, z=OFFSET_DISTANCE)
