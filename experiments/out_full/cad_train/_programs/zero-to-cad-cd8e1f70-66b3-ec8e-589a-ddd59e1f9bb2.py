import sand3d as s3d

BASE_WIDTH = 40.0
BASE_HEIGHT = 20.0
TOP_WIDTH = 45.0
TOP_HEIGHT = 25.0
BASE_THICKNESS = 4.0
SPACER_THICKNESS = 12.0
INSERT_DIAMETER = 6.0
INSERT_LENGTH = 8.0
CHAMFER_DISTANCE = 0.4
MOUNTING_HOLE_DIAMETER = 3.0
MOUNTING_HOLE_SPACING = 28.0
MOUNTING_HOLE_OFFSET = 5.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 3.0
RIB_SPACING = 12.0

plate = s3d.box("base and spacer", BASE_WIDTH, BASE_HEIGHT, BASE_THICKNESS)
loft_height = BASE_THICKNESS + SPACER_THICKNESS
spacer = s3d.extrude("tapered spacer", s3d.rect(BASE_WIDTH, BASE_HEIGHT), loft_height, taper=-8.88, on=plate.face("top"))
s3d.join(plate, spacer)
insert = s3d.cylinder("insert", INSERT_DIAMETER, INSERT_LENGTH)
s3d.join(plate, insert)
s3d.hole(plate, MOUNTING_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNTING_HOLE_SPACING, 2 * MOUNTING_HOLE_OFFSET))
s3d.chamfer(plate, CHAMFER_DISTANCE, angle=20)