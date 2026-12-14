import sand3d as s3d

BAR_LENGTH = 406.4
BAR_HEIGHT = 38.1
BAR_DEPTH = 25.4
HOLE_DIAMETER = 12.7
HOLE_DEPTH = 12.7

bar = s3d.box("Bar", BAR_LENGTH, BAR_HEIGHT, BAR_DEPTH)
s3d.hole(bar, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(2, BAR_LENGTH / 2 - HOLE_DEPTH / 2).turn(ry=90))