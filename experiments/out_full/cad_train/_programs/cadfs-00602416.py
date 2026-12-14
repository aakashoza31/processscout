import sand3d as s3d

HALF_BASE = 60.96
TRIANGLE_HEIGHT = 122.87
EXTRUSION_DEPTH = 10972.8

profile = s3d.poly([(-HALF_BASE, 0), (HALF_BASE, 0), (0, TRIANGLE_HEIGHT)])
shape = s3d.extrude("TriangularExtrusion", profile, EXTRUSION_DEPTH)
