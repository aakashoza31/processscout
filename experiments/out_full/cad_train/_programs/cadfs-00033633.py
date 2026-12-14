import sand3d as s3d

WIDTH = 75.5
HEIGHT = 75.97
DEPTH = 254

solid = s3d.box("ExtrudedRectangle", WIDTH, HEIGHT, DEPTH)
s3d.at(solid, z=DEPTH)