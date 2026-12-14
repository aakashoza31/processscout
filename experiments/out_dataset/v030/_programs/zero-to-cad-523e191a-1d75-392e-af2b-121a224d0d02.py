import sand3d as s3d

BASE_WIDTH = 45.0
BASE_HEIGHT = 90.0
THICKNESS = 12.0
NOTCH_WIDTH = 15.0
NOTCH_HEIGHT = 30.0
EDGE_CHAMFER = 0.5
TOP_FILLET = 1.0
HOLE_DIAMETER = 5.0
COUNTERSINK_DIAMETER = 9.0
HOLE_SPACING = 30.0
COUNTERBORE_DEPTH = 2.0

plate = s3d.extrude("WallMountExtender", s3d.rect(BASE_WIDTH, BASE_HEIGHT), THICKNESS)
s3d.chamfer(plate, EDGE_CHAMFER, angle=45)
s3d.fillet(plate, TOP_FILLET, edges="top")
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING, on=plate.face("bottom")), cbore=(COUNTERSINK_DIAMETER, COUNTERBORE_DEPTH))