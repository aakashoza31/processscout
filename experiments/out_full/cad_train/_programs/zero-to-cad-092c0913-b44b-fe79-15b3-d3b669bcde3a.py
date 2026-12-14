import sand3d as s3d

PLATE_LENGTH = 90.0
PLATE_WIDTH = 70.0
PLATE_THICKNESS = 5.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 6.0
RIB_MARGIN = 8.0
HOLE_DIAMETER = 5.0
HOLE_ROWS = 3
HOLE_COLS = 4
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 20.0
CHAMFER_SIZE = 0.7

plate = s3d.extrude("base", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
left_rib = s3d.at(s3d.extrude("left rib", s3d.rect(RIB_WIDTH, PLATE_WIDTH - 2 * RIB_MARGIN, chamfer=CHAMFER_SIZE), RIB_HEIGHT), x=-PLATE_LENGTH / 2 + RIB_MARGIN, z=PLATE_THICKNESS)
right_rib = s3d.at(s3d.extrude("right rib", s3d.rect(RIB_WIDTH, PLATE_WIDTH - 2 * RIB_MARGIN, chamfer=CHAMFER_SIZE), RIB_HEIGHT), x=PLATE_LENGTH / 2 - RIB_MARGIN, z=PLATE_THICKNESS)
top_rib = s3d.at(s3d.extrude("top rib", s3d.rect(PLATE_LENGTH - 2 * RIB_MARGIN, RIB_WIDTH, chamfer=CHAMFER_SIZE), RIB_HEIGHT), y=PLATE_WIDTH / 2 - RIB_MARGIN, z=PLATE_THICKNESS)
bottom_rib = s3d.at(s3d.extrude("bottom rib", s3d.rect(PLATE_LENGTH - 2 * RIB_MARGIN, RIB_WIDTH, chamfer=CHAMFER_SIZE), RIB_HEIGHT), y=-PLATE_WIDTH / 2 + RIB_MARGIN, z=PLATE_THICKNESS)
s3d.join(plate, left_rib, right_rib, top_rib, bottom_rib)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))