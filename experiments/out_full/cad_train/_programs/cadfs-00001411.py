import sand3d as s3d

RADIUS = 1.5875
EXTRUSION_DEPTH = 165.1
SEGMENT_COUNT = 64

cylinder = s3d.cylinder("SymmetricExtrusion", 2 * RADIUS, EXTRUSION_DEPTH)
s3d.at(cylinder, z=-EXTRUSION_DEPTH / 2)