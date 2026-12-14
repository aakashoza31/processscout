import sand3d as s3d

WIDTH = 258.064
HEIGHT = 105.664
THICKNESS = 0.1778

plate = s3d.box("ExtrudedRectangle", WIDTH, HEIGHT, THICKNESS)
s3d.at(plate, x=0, y=0, z=0)