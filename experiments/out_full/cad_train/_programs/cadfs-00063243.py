import sand3d as s3d

WIDTH = 37.23
DEPTH = 31.66
HEIGHT = 41.9

profile = s3d.poly([(-WIDTH / 2, -DEPTH / 2), (32.77 - WIDTH / 2, -DEPTH / 2), (WIDTH / 2, DEPTH / 2)])
prism = s3d.extrude("TriangularPrism", profile, HEIGHT)