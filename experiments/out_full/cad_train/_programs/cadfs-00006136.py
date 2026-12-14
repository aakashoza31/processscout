import sand3d as s3d

HALF_WIDTH = 4024.92
HEIGHT = 3600
EXTRUSION_DEPTH = 5800

prism = s3d.extrude("TriangularPrism", s3d.poly([(-HALF_WIDTH, 0), (HALF_WIDTH, 0), (0, HEIGHT)]), EXTRUSION_DEPTH)
prism = s3d.transform(prism, y=EXTRUSION_DEPTH, rx=90)
