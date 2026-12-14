import sand3d as s3d

WIDTH = 84.52
DEPTH = 76.2
HEIGHT = 72.2488

part = s3d.box("ExtrudedRectangle", WIDTH, DEPTH, HEIGHT)
s3d.at(part, x=7.55, y=17.28)