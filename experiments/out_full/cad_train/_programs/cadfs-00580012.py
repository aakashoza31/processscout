import sand3d as s3d

LENGTH = 1600.2
HEIGHT = 685.8
BASE_DEPTH = 19.05
ADDED_DEPTH = 152.4
DEPTH = BASE_DEPTH + ADDED_DEPTH

solid = s3d.box("ParametricSolid", LENGTH, HEIGHT, DEPTH)
s3d.at(solid, z=DEPTH / 2)