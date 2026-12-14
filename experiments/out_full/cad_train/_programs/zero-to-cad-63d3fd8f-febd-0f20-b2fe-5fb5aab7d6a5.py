import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 5.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 6.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 25.0
HOLE_ROWS = 2
HOLE_COLUMNS = 4
SLOT_LENGTH = 30.0
SLOT_WIDTH = 10.0
RIB_LENGTH = 40.0
RIB_WIDTH = 5.0
RIB_DEPTH = 2.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))
s3d.hole(plate, SLOT_WIDTH, depth=None, on=(0, 0))
slot_bar = s3d.extrude("Slot middle cutter", s3d.rect(SLOT_LENGTH - SLOT_WIDTH, SLOT_WIDTH), PLATE_THICKNESS)
s3d.cut(plate, slot_bar)
s3d.hole(plate, SLOT_WIDTH, on=[(-((SLOT_LENGTH - SLOT_WIDTH) / 2), 0), ((SLOT_LENGTH - SLOT_WIDTH) / 2, 0)])
grooves = s3d.extrude("Groove cutter", s3d.rect(RIB_LENGTH, RIB_WIDTH), RIB_DEPTH)
grooves = s3d.at(grooves, x=-PLATE_WIDTH / 4, z=PLATE_THICKNESS - RIB_DEPTH)
groove2 = s3d.at(s3d.copy(grooves), x=PLATE_WIDTH / 4)
s3d.cut(plate, grooves, groove2)