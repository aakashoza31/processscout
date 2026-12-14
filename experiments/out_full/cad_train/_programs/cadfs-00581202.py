import sand3d as s3d

WIDTH = 80
HEIGHT = 80
THICKNESS = 20
OFFSET = 25

plate = s3d.at(s3d.box("Plate", WIDTH, HEIGHT, THICKNESS), z=OFFSET)