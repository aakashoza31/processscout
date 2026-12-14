import sand3d as s3d

WIDTH = 381
HEIGHT = 304.8
DEPTH = 2.9464

plate = s3d.extrude("ExtrudedRectangle", s3d.rect(WIDTH, HEIGHT), DEPTH, both=True)
s3d.at(plate, z=DEPTH / 2)