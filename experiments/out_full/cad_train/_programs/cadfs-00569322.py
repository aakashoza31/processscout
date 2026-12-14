import sand3d as s3d

RADIUS = 13
EXTRUSION_DEPTH = 170
EXTRUSION_OFFSET = 25
SEGMENT_COUNT = 96

cylinder = s3d.at(s3d.cylinder("ExtrudedCircle", 2 * RADIUS, EXTRUSION_DEPTH), z=EXTRUSION_OFFSET)
