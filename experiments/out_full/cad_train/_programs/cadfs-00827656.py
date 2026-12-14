import sand3d as s3d

LARGE_DIAMETER = 20
LARGE_DEPTH = 48 / 2
SMALL_DIAMETER = 8
SMALL_DEPTH = 19
EXTRUSION_OFFSET = 25

large = s3d.cylinder("large", LARGE_DIAMETER, LARGE_DEPTH)
small = s3d.at(s3d.cylinder("small", SMALL_DIAMETER, SMALL_DEPTH), z=LARGE_DEPTH)
part = s3d.join(large, small)
s3d.transform(part, z=EXTRUSION_OFFSET)
