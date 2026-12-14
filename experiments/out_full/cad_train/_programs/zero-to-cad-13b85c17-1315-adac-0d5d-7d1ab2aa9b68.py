import sand3d as s3d

PLATE_WIDTH = 70.0
PLATE_DEPTH = 20.0
PLATE_THICKNESS = 8.0
POCKET_WIDTH = 50.0
POCKET_DEPTH = 12.0
POCKET_THICKNESS = 4.0
HOLE_DIAMETER = 3.5
HOLE_SPACING = 15.0
CHAMFER_DISTANCE = 1.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 5.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=POCKET_THICKNESS, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(5, 1, HOLE_SPACING))
ribs = s3d.at(s3d.box("Side ribs", PLATE_THICKNESS, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(2, 1, PLATE_WIDTH + PLATE_THICKNESS).move(y=0))
s3d.join(plate, ribs)
s3d.chamfer(plate, CHAMFER_DISTANCE, angle=30)