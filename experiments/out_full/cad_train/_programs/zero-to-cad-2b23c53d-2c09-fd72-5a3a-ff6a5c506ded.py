import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 8.0
POCKET_LENGTH = 40.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 5.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
HOLE_ROWS = 2
HOLE_COLS = 3
CHAMFER_DISTANCE = 1.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 3.0
RIB_OFFSET = 10.0

plate = s3d.at(s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS), z=RIB_HEIGHT)
s3d.pocket(plate, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))
s3d.chamfer(plate, CHAMFER_DISTANCE, angle=1)
rib = s3d.extrude("Reinforcing rib", s3d.rect(PLATE_LENGTH, RIB_THICKNESS), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(1, 2, 0, PLATE_WIDTH - 2 * RIB_OFFSET))
s3d.join(plate, ribs)