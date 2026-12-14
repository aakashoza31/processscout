import sand3d as s3d

OUTER_WIDTH = 90.0
OUTER_HEIGHT = 45.0
DEPTH = 6.0
WALL_THICKNESS = 1.5
NOTCH_WIDTH = 20.0
NOTCH_HEIGHT = 5.0
NOTCH_DEPTH = 2.0
TAB_WIDTH = 12.0
TAB_HEIGHT = 8.0
TAB_DEPTH = 2.0
EDGE_CHAMFER = 0.5
CLEARANCE_HOLE_DIAMETER = 4.0
HOLE_EDGE_MARGIN = 5.0

plate = s3d.extrude("TemperatureControllerBracket", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, chamfer=EDGE_CHAMFER), DEPTH)
s3d.pocket(plate, s3d.rect(NOTCH_WIDTH, NOTCH_HEIGHT), depth=NOTCH_DEPTH, on=plate.face("top").move(y=OUTER_HEIGHT / 2 - NOTCH_HEIGHT / 2))
s3d.pocket(plate, s3d.rect(TAB_WIDTH, TAB_HEIGHT), depth=TAB_DEPTH, on=plate.face("top").move(x=OUTER_WIDTH / 2 - TAB_WIDTH / 2))
s3d.pocket(plate, s3d.rect(TAB_WIDTH, TAB_HEIGHT), depth=TAB_DEPTH, on=plate.face("top").move(x=-(OUTER_WIDTH / 2 - TAB_WIDTH / 2)))
s3d.hole(plate, CLEARANCE_HOLE_DIAMETER, on=s3d.grid(4, 2, (OUTER_WIDTH - 2 * HOLE_EDGE_MARGIN) / 3, -(OUTER_HEIGHT - 2 * HOLE_EDGE_MARGIN)))