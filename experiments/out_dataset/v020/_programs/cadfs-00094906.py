import sand3d as s3d

TRIANGLE_BASE = 30.48
TRIANGLE_HEIGHT = 30.49
DEPTH = 88.9

prism = s3d.extrude("TriangularPrism", s3d.poly([(-TRIANGLE_BASE / 2, 0), (TRIANGLE_BASE / 2, 0), (0, TRIANGLE_HEIGHT)]), DEPTH)