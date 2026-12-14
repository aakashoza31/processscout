import sand3d as s3d

WIDTH = 1050
HEIGHT = 650
THICKNESS = 0.5
OFFSET = 25

plate = s3d.box("ExtrudedRectangle", WIDTH, THICKNESS, HEIGHT)
s3d.at(plate, z=0)