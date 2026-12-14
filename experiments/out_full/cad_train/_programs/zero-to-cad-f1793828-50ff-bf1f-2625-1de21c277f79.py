import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 4.0
HOLE_DIAMETER = 5.5
HOLE_SPACING_X = 40.0
HOLE_SPACING_Y = 20.0
FILLET_RADIUS = 0.5
CHAMFER_DISTANCE = 0.8
SPACER_HEIGHT = 5.0
SPACER_RADIUS = 6.0
RIB_HEIGHT = 2.0
RIB_MARGIN = 10.0
RIB_THICKNESS = 5.0

plate = s3d.at(s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS), z=RIB_HEIGHT)
spacer = s3d.at(s3d.cylinder("Spacer", SPACER_RADIUS * 2, SPACER_HEIGHT), z=RIB_HEIGHT)
s3d.join(plate, spacer)
s3d.pocket(plate, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X / 2, HOLE_SPACING_Y / 2))
long_rib = s3d.box("Long rib", PLATE_LENGTH - RIB_MARGIN, RIB_THICKNESS, RIB_HEIGHT)
cross_rib = s3d.box("Cross rib", RIB_THICKNESS, PLATE_WIDTH - RIB_MARGIN, RIB_HEIGHT)
s3d.join(plate, long_rib, cross_rib)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top")
s3d.fillet(plate, FILLET_RADIUS, edges="top")
s3d.fillet(plate, FILLET_RADIUS, edges="bottom")