import sand3d as s3d

HALF_WIDTH = 300.0
UPPER_Y = 285.0
LOWER_Y = -285.0
NOTCH_HALF_WIDTH = 67.61
NOTCH_Y = -160.0
MAIN_DEPTH = 360.0
TAB_INNER_X = 120.0
TAB_HEIGHT = 180.0
TAB_DEPTH = 120.0

body = s3d.extrude("main_body", s3d.poly([(HALF_WIDTH, UPPER_Y), (-HALF_WIDTH, UPPER_Y), (-HALF_WIDTH, LOWER_Y), (-NOTCH_HALF_WIDTH, LOWER_Y), (-NOTCH_HALF_WIDTH, NOTCH_Y), (NOTCH_HALF_WIDTH, NOTCH_Y), (NOTCH_HALF_WIDTH, LOWER_Y), (HALF_WIDTH, LOWER_Y)]), MAIN_DEPTH)
right_tab = s3d.extrude("right_tab", s3d.poly([(HALF_WIDTH, 0.0), (HALF_WIDTH, TAB_HEIGHT), (TAB_INNER_X, 0.0)]), TAB_DEPTH)
left_tab = s3d.extrude("left_tab", s3d.poly([(-HALF_WIDTH, 0.0), (-TAB_INNER_X, 0.0), (-HALF_WIDTH, TAB_HEIGHT)]), TAB_DEPTH)
s3d.transform(right_tab, x=0, y=UPPER_Y + TAB_DEPTH, z=0, rx=90)
s3d.transform(left_tab, x=0, y=UPPER_Y + TAB_DEPTH, z=0, rx=90)
s3d.join(body, right_tab, left_tab)