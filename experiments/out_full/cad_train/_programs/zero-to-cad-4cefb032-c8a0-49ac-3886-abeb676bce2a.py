import sand3d as s3d

WIDTH = 70.0
DEPTH = 45.0
THICKNESS = 8.0
RIB_HEIGHT = 4.0
RIB_BASE = 30.0
CHAMFER = 0.8
PILOT_DIAMETER = 3.5
COUNTERBORE_DIAMETER = 6.0
COUNTERBORE_DEPTH = 3.0
HOLE_X = 20.0 - WIDTH / 2
HOLE_Y = 15.0 - DEPTH / 2

plate = s3d.box("Plate", WIDTH, DEPTH, THICKNESS)
s3d.chamfer(plate, CHAMFER)
rib = s3d.extrude("Rib", s3d.polygon(3, RIB_BASE), RIB_HEIGHT)
rib = s3d.at(rib, z=THICKNESS)
s3d.join(plate, rib)
s3d.hole(plate, PILOT_DIAMETER, on=(HOLE_X, HOLE_Y))