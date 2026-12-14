import sand3d as s3d

PLATE_WIDTH = 25.4
PLATE_DEPTH = 25.4
PLATE_THICKNESS = 2.54
PLATE_X_MIN = -9.72
PLATE_Y_MIN = -7.03
RAIL_X_MIN = -2.1
RAIL_WIDTH = 10.16
RAIL_DEPTH = 2.54
RAIL_HEIGHT = 1.4224
SLOT_WIDTH = 2.032
EDGE_RECESS_DEPTH = 0.889
GROOVE_DEPTH = 0.0508
TAB_WIDTH = 1.09
TAB_HEIGHT = 0.7112

plate = s3d.box("plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
rail = s3d.at(s3d.box("rail", RAIL_WIDTH, RAIL_DEPTH, RAIL_HEIGHT), x=RAIL_X_MIN + RAIL_WIDTH / 2 - (PLATE_X_MIN + PLATE_WIDTH / 2), y=RAIL_DEPTH / 2 - PLATE_DEPTH / 2, z=PLATE_THICKNESS)
s3d.join(plate, rail)
s3d.hole(plate, SLOT_WIDTH, on=[(-0.953 + SLOT_WIDTH / 2 - (PLATE_X_MIN + PLATE_WIDTH / 2), RAIL_DEPTH / 2 - PLATE_DEPTH / 2), (4.89 + SLOT_WIDTH / 2 - (PLATE_X_MIN + PLATE_WIDTH / 2), RAIL_DEPTH / 2 - PLATE_DEPTH / 2)], depth=PLATE_THICKNESS + RAIL_HEIGHT)

def tab(x_start):
    profile = s3d.poly([(0, 0), (TAB_WIDTH, 0), (TAB_WIDTH, TAB_HEIGHT)])
    piece = s3d.extrude("tab", profile, RAIL_DEPTH)
    return s3d.at(piece, x=x_start + TAB_WIDTH / 2 - (PLATE_X_MIN + PLATE_WIDTH / 2), y=RAIL_DEPTH / 2 - PLATE_DEPTH / 2, z=PLATE_THICKNESS, ry=90)

s3d.join(plate, tab(4.49), tab(5.22))
left_width = RAIL_X_MIN - PLATE_X_MIN
right_start = RAIL_X_MIN + RAIL_WIDTH
right_width = PLATE_X_MIN + PLATE_WIDTH - right_start
left_cut = s3d.at(s3d.box("left relief", left_width, RAIL_DEPTH, EDGE_RECESS_DEPTH), x=(PLATE_X_MIN + left_width / 2) - (PLATE_X_MIN + PLATE_WIDTH / 2), y=RAIL_DEPTH / 2 - PLATE_DEPTH / 2, z=PLATE_THICKNESS - EDGE_RECESS_DEPTH / 2)
right_cut = s3d.at(s3d.box("right relief", right_width, RAIL_DEPTH, EDGE_RECESS_DEPTH), x=(right_start + right_width / 2) - (PLATE_X_MIN + PLATE_WIDTH / 2), y=RAIL_DEPTH / 2 - PLATE_DEPTH / 2, z=PLATE_THICKNESS - EDGE_RECESS_DEPTH / 2)
s3d.cut(plate, left_cut, right_cut)
groove = s3d.box("underside groove", PLATE_WIDTH + 2.0, PLATE_DEPTH, GROOVE_DEPTH)
s3d.cut(plate, groove)