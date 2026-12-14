import sand3d as s3d

BASE_LENGTH = 70
HEIGHT = 40
DEPTH = 50

prism = s3d.extrude("TriangularPrism", s3d.poly([(-BASE_LENGTH / 2, -HEIGHT / 2), (BASE_LENGTH / 2, -HEIGHT / 2), (-BASE_LENGTH / 2, HEIGHT / 2)]), DEPTH)