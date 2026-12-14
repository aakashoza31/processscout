import sand3d as s3d

LENGTH = 1524
HEIGHT = 50.8
DEPTH = 50.8
WALL_THICKNESS = 3.175

body = s3d.box("ShelledRectangularPrism", HEIGHT, DEPTH, LENGTH)
tube = s3d.shell(body, WALL_THICKNESS, open="top bottom")
s3d.transform(tube, x=0, y=0, z=LENGTH / 2, ry=90)