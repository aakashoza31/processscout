import sand3d as s3d

WIDTH = 25.4
LENGTH = 254.0
DEPTH = 25.4

bar = s3d.at(s3d.box("ExtrudedRectangle", WIDTH, LENGTH, DEPTH), x=0, y=0)