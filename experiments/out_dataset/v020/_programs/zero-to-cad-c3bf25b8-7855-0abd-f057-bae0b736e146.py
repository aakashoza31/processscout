import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 50.0
THICKNESS = 5.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
HOLE_OFFSET_Y = 12.0
CHAMFER = 0.5
RIB_WIDTH = 6.0
RIB_HEIGHT = 16.0

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, chamfer=CHAMFER), THICKNESS)
s3d.pocket(plate, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=THICKNESS, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING).move(y=HOLE_OFFSET_Y))