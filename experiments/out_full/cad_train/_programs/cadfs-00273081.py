import sand3d as s3d

WIDTH = 30480.0
HEIGHT = 30480.0
DEPTH = 25.4

plate = s3d.extrude("ExtrudedRectangle", s3d.rect(WIDTH, HEIGHT), DEPTH)
s3d.at(plate, z=0)
