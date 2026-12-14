import sand3d as s3d

BASE_WIDTH = 10000
APEX_OFFSET = 3000
HEIGHT = 4000
DEPTH = 8000

prism = s3d.extrude("TriangularPrism", s3d.poly([(-BASE_WIDTH / 2, 0), (BASE_WIDTH / 2, 0), (APEX_OFFSET, HEIGHT)]), DEPTH)
prism = s3d.transform(prism, y=DEPTH / 2, rx=90)