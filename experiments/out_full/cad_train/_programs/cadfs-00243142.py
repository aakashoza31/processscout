import sand3d as s3d

WIDTH = 5.0
HEIGHT = 3.0
DEPTH = 4.0

prism = s3d.extrude("TriangularPrism", s3d.poly([(-WIDTH / 2, -HEIGHT / 2), (WIDTH / 2, -HEIGHT / 2), (-WIDTH / 2, HEIGHT / 2)]), DEPTH)