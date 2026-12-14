import sand3d as s3d

RAIL_LENGTH = 100.0
RAIL_WIDTH = 30.0
RAIL_THICKNESS = 5.0
GROOVE_WIDTH = 8.0
GROOVE_DEPTH = 2.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 10.0
HOLE_ROWS = 2
STAGGER_OFFSET = HOLE_SPACING_Y / 2.0
CHAMFER_SIZE = 1.0
TAB_WIDTH = 15.0
TAB_HEIGHT = 12.0

rail = s3d.extrude("Rail", s3d.poly([
    (-RAIL_LENGTH / 2, -RAIL_WIDTH / 2),
    (RAIL_LENGTH / 2 - CHAMFER_SIZE, -RAIL_WIDTH / 2),
    (RAIL_LENGTH / 2, -RAIL_WIDTH / 2 + CHAMFER_SIZE),
    (RAIL_LENGTH / 2, RAIL_WIDTH / 2 - CHAMFER_SIZE),
    (RAIL_LENGTH / 2 - CHAMFER_SIZE, RAIL_WIDTH / 2),
    (-RAIL_LENGTH / 2, RAIL_WIDTH / 2),
]), RAIL_THICKNESS)

s3d.pocket(rail, s3d.rect(RAIL_LENGTH - 10.0, GROOVE_WIDTH), depth=GROOVE_DEPTH, on=rail.face("top"))

tab_x = -RAIL_LENGTH / 2 + TAB_WIDTH / 2
tab_y = RAIL_WIDTH / 2 - TAB_HEIGHT / 2
s3d.pocket(rail, s3d.rect(TAB_WIDTH, TAB_HEIGHT), depth=RAIL_THICKNESS, on=s3d.Frame((tab_x, tab_y, RAIL_THICKNESS)))

s3d.hole(rail, HOLE_DIAMETER, on=[
    (-40.0, -10.0), (-40.0, 0.0),
    (-20.0, -5.0), (-20.0, 5.0),
    (0.0, -10.0), (0.0, 0.0),
    (20.0, -5.0), (20.0, 5.0),
    (40.0, -10.0), (40.0, 0.0),
])