import sand3d as s3d

LENGTH = 80.0
WIDTH = 40.0
THICKNESS = 8.0
CHAMFER_DIST = 2.0
HOLE_DIA = 5.0
HOLE_OFFSET = 10.0
HOLE_ROWS = 2
HOLE_COLS = 3
RIB_WIDTH = 10.0
RIB_THICKNESS = 2.0
BOTTOM_CHAMFER = 0.5

plate = s3d.extrude("Bracket", s3d.rect(WIDTH, LENGTH, chamfer=CHAMFER_DIST), THICKNESS)
s3d.hole(plate, HOLE_DIA, on=s3d.grid(HOLE_COLS, HOLE_ROWS, (WIDTH - 2 * HOLE_OFFSET - HOLE_DIA) / (HOLE_COLS - 1), (LENGTH - 2 * HOLE_OFFSET - HOLE_DIA) / (HOLE_ROWS - 1)))
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, LENGTH - 20), RIB_THICKNESS)
rib = s3d.chamfer(rib, BOTTOM_CHAMFER, edges="bottom")
rib = s3d.at(rib, z=-RIB_THICKNESS + BOTTOM_CHAMFER)
plate = s3d.at(plate, z=BOTTOM_CHAMFER)
s3d.join(plate, rib)