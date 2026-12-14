import sand3d as s3d

PLATE_LENGTH = 100
PLATE_WIDTH = 80
PLATE_THICKNESS = 8
RIB_THICKNESS = 4
RIB_WIDTH = 5
RIB_HEIGHT = 50
RIB_SPACING_X = 20
RIB_SPACING_Y = 30
HOLE_DIAMETER = 6
HOLE_SPACING_X = 25
HOLE_SPACING_Y = 30
NUM_ROWS = 5
NUM_COLS = 4
CHAMFER_DISTANCE = 2

plate = s3d.extrude("Base", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS)
ribs = s3d.at(s3d.extrude("Ribs", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_THICKNESS), on=s3d.grid(5, 2, RIB_SPACING_X, RIB_SPACING_Y).move(y=-10))
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_DIAMETER, on=[(-27.5, -25), (-2.5, -25), (22.5, -25), (47.5, -25), (-15, 5), (10, 5), (35, 5), (-27.5, 35), (-2.5, 35), (22.5, 35), (47.5, 35)])