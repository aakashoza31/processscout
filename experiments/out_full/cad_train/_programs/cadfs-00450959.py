import sand3d as s3d

PLATE_WIDTH = 132.0
PLATE_HEIGHT = 69.0
CORNER_CHAMFER = 2.0
PLATE_DEPTH = 10.0
LARGE_HOLE_DIAMETER = 6.65
SMALL_HOLE_DIAMETER = 6.6

plate = s3d.extrude("plate", s3d.poly([(-66, -30.5), (-64, -32.5), (64, -32.5), (66, -30.5), (66, 30.5), (64, 32.5), (-64, 32.5), (-66, 30.5)]), PLATE_DEPTH)
s3d.hole(plate, LARGE_HOLE_DIAMETER, on=s3d.grid(2, 2, 42, 35))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=s3d.grid(2, 2, 106, 35))