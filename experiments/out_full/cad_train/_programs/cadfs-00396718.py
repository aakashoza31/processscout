import sand3d as s3d

OUTER_RADIUS = 33.61
EXTRUSION_DEPTH = 25.4
SEGMENT_COUNT = 128

cylinder = s3d.cylinder("cylinder", OUTER_RADIUS * 2, EXTRUSION_DEPTH)
s3d.at(cylinder, z=0)
