import sand3d as s3d
PLATE_LENGTH = 100
PLATE_WIDTH = 80
PLATE_THICKNESS = 5
RIB_HEIGHT = 3
RIB_OFFSET = 5
HOLE_DIAMETER = 8
HOLE_SPACING_X = 20
HOLE_SPACING_Y = 20
HOLE_ROWS = 3
HOLE_COLS = 4
EDGE_CHAMFER = 1
plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
rim = s3d.extrude("Rib", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), RIB_HEIGHT, on=plate.face("top"))
s3d.pocket(rim, s3d.rect(PLATE_LENGTH - 2 * RIB_OFFSET, PLATE_WIDTH - 2 * RIB_OFFSET), depth=RIB_HEIGHT, on=rim.face("top"))
s3d.join(plate, rim)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))
s3d.chamfer(plate, EDGE_CHAMFER, edges="side")