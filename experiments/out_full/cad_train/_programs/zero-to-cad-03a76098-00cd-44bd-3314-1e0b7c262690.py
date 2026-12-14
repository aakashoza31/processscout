import sand3d as s3d
LENGTH = 80.0
WIDTH = 30.0
THICKNESS = 5.0
RIB_HEIGHT = 12.0
RIB_THICKNESS = 3.0
HOLE_DIAMETER = 4.0
CBORE_DIAMETER = 6.5
CBORE_DEPTH = 4.0
OFFSET_X = 15.0
OFFSET_Y = 10.0
CHAMFER = 0.8
FILLET_RADIUS = 0.5

plate = s3d.box("plate", LENGTH, WIDTH, THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, THICKNESS), x=0, y=WIDTH / 2, rz=45)
s3d.join(plate, rib)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, LENGTH - 2 * OFFSET_X, WIDTH - 2 * OFFSET_Y), cbore=(CBORE_DIAMETER, CBORE_DEPTH))
s3d.soften(plate, FILLET_RADIUS, angle=20)
s3d.at(plate, x=-LENGTH / 2)