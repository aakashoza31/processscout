import sand3d as s3d

LENGTH = 80.0
WIDTH = 40.0
THICKNESS = 8.0
WEB_WIDTH = 12.0
RIB_HEIGHT = 4.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
MARGIN_X = 10.0
MARGIN_Y = 10.0
BEVEL_DISTANCE = 2.0

plate = s3d.box("Bracket", LENGTH, WIDTH, THICKNESS)
s3d.chamfer(plate, BEVEL_DISTANCE, edges="side")
rib = s3d.at(s3d.box("Rib", WEB_WIDTH, LENGTH, RIB_HEIGHT), z=THICKNESS)
s3d.join(plate, rib)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(4, 2, HOLE_SPACING_X, HOLE_SPACING_Y).move(y=-2.5))