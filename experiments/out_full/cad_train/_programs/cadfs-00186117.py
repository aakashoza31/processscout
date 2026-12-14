import sand3d as s3d

WIDTH = 7.31
HEIGHT = 3.49
DEPTH = 25.4
HOLE_DIAMETER = 2.8956
HOLE_SPACING = 5.58
HOLE_Y = 0.0236

part = s3d.box("Part", WIDTH, HEIGHT, DEPTH)
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING).move(y=HOLE_Y))