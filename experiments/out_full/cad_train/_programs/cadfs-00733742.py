import sand3d as s3d

WIDTH = 5000
DEPTH = 5000
HEIGHT = 50

s3d.at(s3d.box("ExtrudedRectangle", WIDTH, DEPTH, HEIGHT), z=0)