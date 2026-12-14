import sand3d as s3d
import math
OUTER_DIAMETER = 40.0
BASE_THICKNESS = 5.0
RIDGE_OUTER_DIAMETER = 30.0
RIDGE_INNER_DIAMETER = 20.0
RIDGE_HEIGHT = 2.0
M3_HOLE_DIA = 3.2
THREAD_CLEARANCE = 0.2
CHAMFER_DISTANCE = 0.5
TAB_WIDTH = 12.0
TAB_THICKNESS = 5.0
TAB_HEIGHT = 8.0
NOTCH_WIDTH = 6.0
NOTCH_DEPTH = 3.0
NOTCH_HEIGHT = 2.5
TAB_OVERLAP = 2.0
base = s3d.cylinder("Spacer", OUTER_DIAMETER, BASE_THICKNESS)
ridge = s3d.at(s3d.tube("Ridge", RIDGE_OUTER_DIAMETER, RIDGE_INNER_DIAMETER, RIDGE_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, ridge)
s3d.hole(base, M3_HOLE_DIA + THREAD_CLEARANCE)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top", angle=30)
tab_x = OUTER_DIAMETER / 2 - TAB_WIDTH / 2 + TAB_OVERLAP
tab = s3d.at(s3d.box("Orientation tab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT), x=tab_x, z=BASE_THICKNESS / 2)
s3d.join(base, tab)
s3d.pocket(base, s3d.rect(NOTCH_WIDTH, NOTCH_DEPTH), depth=NOTCH_HEIGHT, on=s3d.bbox(base, "+Z").move(x=tab_x))