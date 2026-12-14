import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 30.0
PLATE_THICKNESS = 5.0
RIDGE_HEIGHT = 5.0
RIDGE_WIDTH = 10.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 12.0
HOLE_SPACING_Y = 8.0
HOLE_ROWS = 2
HOLE_COLS = 4
CORNER_FILLET_RADIUS = 3.0
EDGE_CHAMFER = 0.5
RIB_HEIGHT = 2.0
RIB_WIDTH = 4.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_FILLET_RADIUS), PLATE_THICKNESS)
s3d.at(plate, z=RIB_HEIGHT)
ridge = s3d.at(s3d.box("ridge", RIDGE_WIDTH, PLATE_WIDTH, RIDGE_HEIGHT), z=RIB_HEIGHT + PLATE_THICKNESS)
rib_length = PLATE_LENGTH - 10
rib_offset_y = PLATE_WIDTH / 2 - RIB_WIDTH / 2 - 2
ribs = s3d.at(s3d.box("ribs", rib_length, RIB_WIDTH, RIB_HEIGHT), x=0, y=rib_offset_y, z=0)
rib_pair = s3d.transform(s3d.copy(ribs), mirror="y")
s3d.join(plate, ridge, ribs, rib_pair)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))
s3d.chamfer(plate, EDGE_CHAMFER, edges="bottom")