import sand3d as s3d

WIDTH = 37.87
DEPTH = 29.26
HEIGHT = 100
TOP_SIZE = 0.001

base = s3d.rect(WIDTH, DEPTH)
tip = s3d.at(s3d.rect(TOP_SIZE, TOP_SIZE), x=1.17, y=-0.948, z=HEIGHT)
pyramid = s3d.loft("Loft", s3d.at(base), tip)