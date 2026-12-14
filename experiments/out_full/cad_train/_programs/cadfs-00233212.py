import sand3d as s3d

WIDTH = 139.7
HEIGHT = 2641.6
DEPTH = 139.7
HOLE_D = 25.4
HOLE_Y = 278.6

plate = s3d.box("ExtrudedRectangle", WIDTH, HEIGHT, DEPTH)
s3d.hole(plate, HOLE_D, on=(0, HOLE_Y))