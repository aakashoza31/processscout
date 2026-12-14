import sand3d as s3d

MAIN_WIDTH = 70.0
MAIN_DEPTH = 30.0
MAIN_HEIGHT = 10.0
TAB_WIDTH = 20.0
HOLE_DIAMETER = 6.0
MID_CUT_WIDTH = 2.0
FILLET_RADIUS = 0.3
CHAMFER_DISTANCE = 0.5
CUT_DEPTH = MAIN_HEIGHT * 0.8

left_x = -MAIN_WIDTH / 2 - TAB_WIDTH / 2
right_x = MAIN_WIDTH / 2 + TAB_WIDTH / 2
half_depth = MAIN_DEPTH / 2
part = s3d.extrude("Part", s3d.poly([
    (left_x + CHAMFER_DISTANCE, -half_depth),
    (right_x - CHAMFER_DISTANCE, -half_depth),
    (right_x, -half_depth + CHAMFER_DISTANCE),
    (right_x, half_depth - CHAMFER_DISTANCE),
    (right_x - CHAMFER_DISTANCE, half_depth),
    (left_x + CHAMFER_DISTANCE, half_depth),
    (left_x, half_depth - CHAMFER_DISTANCE),
    (left_x, -half_depth + CHAMFER_DISTANCE),
]), MAIN_HEIGHT)
s3d.hole(part, HOLE_DIAMETER)
slot = s3d.at(s3d.box("slot", MID_CUT_WIDTH, MAIN_DEPTH + TAB_WIDTH + 2.0, CUT_DEPTH), x=-TAB_WIDTH / 2)
s3d.cut(part, slot)