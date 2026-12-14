import sand3d as s3d

PLATE_WIDTH = 70.0
PLATE_DEPTH = 40.0
PLATE_THICKNESS = 5.0
OUTER_FILLET = 2.0
LATCH_WIDTH = 30.0
LATCH_HEIGHT = 10.0
CHAMFER = 0.5
HOLE_DIAMETER = 3.5
CBORE_DIAMETER = 6.0
CBORE_DEPTH = 3.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_THICKNESS)
s3d.fillet(plate, OUTER_FILLET, edges="top")
s3d.chamfer(plate, CHAMFER, edges="side")
s3d.pocket(plate, s3d.rect(LATCH_WIDTH, LATCH_HEIGHT), depth=PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=[(20.0, 0.0)], cbore=(CBORE_DIAMETER, CBORE_DEPTH))