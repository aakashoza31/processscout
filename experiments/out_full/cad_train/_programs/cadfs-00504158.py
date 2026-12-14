import sand3d as s3d

WIDTH = 178
HEIGHT = 127
THICKNESS = 0.1
OFFSET = 25

plate = s3d.at(s3d.box("RectangularPlate", WIDTH, HEIGHT, THICKNESS), z=OFFSET)