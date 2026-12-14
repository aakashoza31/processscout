import sand3d as s3d

WIDTH = 1562.1
HEIGHT = 914.4
THICKNESS = 11.1125
OFFSET = 25.4

plate = s3d.at(s3d.box("Plate", WIDTH, HEIGHT, THICKNESS), z=OFFSET)