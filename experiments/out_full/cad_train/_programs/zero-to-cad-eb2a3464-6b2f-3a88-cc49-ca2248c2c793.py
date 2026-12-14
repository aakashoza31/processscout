import sand3d as s3d

WIDTH = 80.0
DEPTH = 50.0
THICKNESS = 8.0
CHAMFER = 2.0
RIB_WIDTH = 10.0
RIB_LENGTH = 30.0
RIB_HEIGHT = 2.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 5.0
HOLE_X1 = -7.5
HOLE_X2 = 12.5

base = s3d.at(s3d.box("Base", WIDTH, DEPTH, THICKNESS), x=2.5)
s3d.chamfer(base, CHAMFER, edges="all")
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), x=-37.5, z=THICKNESS)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[(HOLE_X1, 0, THICKNESS), (HOLE_X2, 0, THICKNESS)])