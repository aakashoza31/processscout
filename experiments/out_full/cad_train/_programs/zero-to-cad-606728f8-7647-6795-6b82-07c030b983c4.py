import sand3d as s3d

WIDTH = 70.0
DEPTH = 30.0
HEIGHT = 10.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 2.0
RIB_SPACING = 5.0
RIB_LENGTH = 30.0
HOLE_DIAMETER = 3.0
BLIND_DEPTH = 5.0
HOLE_SPACING_X = 25.0
HOLE_SPACING_Y = 5.0
CHAMFER = 0.5
FILLET_RADIUS = 0.8

plate = s3d.box("Part", WIDTH, DEPTH, HEIGHT)
s3d.chamfer(plate, CHAMFER, edges="side")
s3d.fillet(plate, FILLET_RADIUS, edges="top")
s3d.hole(plate, HOLE_DIAMETER, depth=BLIND_DEPTH, on=s3d.grid(2, 4, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=-5, z=HEIGHT))