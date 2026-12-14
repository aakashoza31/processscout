import sand3d as s3d

WIDTH = 80.0
DEPTH = 60.0
THICKNESS = 6.0
RIB_WIDTH = 20.0
RIB_LENGTH = 40.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 6.0
HOLE_DIAMETER = 3.4
HOLE_CLEARANCE = 4.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0
HOLE_ROWS = 2
HOLE_COLUMNS = 3
CHAMFER = 0.8
FILLET = 1.2

plate = s3d.extrude("plate", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER), THICKNESS)
rib = s3d.extrude("rib", s3d.rect(RIB_LENGTH, RIB_WIDTH), RIB_HEIGHT)
rib = s3d.at(rib, z=THICKNESS)
s3d.fillet(rib, FILLET, edges="top")
s3d.join(plate, rib)
s3d.hole(plate, HOLE_CLEARANCE, on=s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))