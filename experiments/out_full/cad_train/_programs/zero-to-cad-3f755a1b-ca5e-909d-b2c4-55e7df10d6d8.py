import sand3d as s3d

LENGTH = 100.0
WIDTH = 30.0
THICKNESS = 8.0
EDGE_MARGIN = 3.0
RIB_SPACING = 12.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 5.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 10.0
HOLE_SPACING_Y = 15.0
CHAMFER_SIZE = 1.0

base = s3d.box("Base", WIDTH, THICKNESS, LENGTH)
s3d.chamfer(base, CHAMFER_SIZE, angle=45)
holes = s3d.grid(2, 4, HOLE_SPACING_X, HOLE_SPACING_Y).turn(rx=90).move(x=-7.0, z=25.5)
s3d.hole(base, HOLE_DIAMETER, on=holes)