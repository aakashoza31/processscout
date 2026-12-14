import sand3d as s3d

OUTER_RADIUS = 20
EXTRUSION_DEPTH = 35.56
OFFSET_DISTANCE = 25.4
SEGMENTS = 128

cylinder = s3d.cylinder("cylinder", OUTER_RADIUS * 2, EXTRUSION_DEPTH)
cylinder = s3d.at(cylinder, z=OFFSET_DISTANCE)