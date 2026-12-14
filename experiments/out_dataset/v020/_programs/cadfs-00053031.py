import sand3d as s3d

BASE_LENGTH = 76.2
HEIGHT = 127.0
EXTRUSION_DEPTH = 6.35

prism = s3d.extrude("TriangularPrism", s3d.poly([(-BASE_LENGTH / 2, 0), (BASE_LENGTH / 2, 0), (-BASE_LENGTH / 2, HEIGHT)]), EXTRUSION_DEPTH)