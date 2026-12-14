import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 6.0
FRAME_WIDTH = 20.0
FRAME_THICKNESS = 8.0
HOLE_OFFSET = 30.0
HOLE_DIAMETER = 5.0
COUNTERSINK_DIAMETER = 8.5
COUNTERSINK_DEPTH = 2.0
CHAMFER_DISTANCE = 1.0
POCKET_DEPTH = 3.0
POCKET_RECT_X = 40.0
POCKET_RECT_Y = 30.0
POCKET_RADIUS = 15.0
CUTTER_EXTRA = CHAMFER_DISTANCE

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
rect_cutter = s3d.at(s3d.extrude("rectangular pocket cutter", s3d.rect(POCKET_RECT_X, POCKET_RECT_Y), POCKET_DEPTH + CUTTER_EXTRA), z=BASE_THICKNESS - POCKET_DEPTH - CUTTER_EXTRA / 2)
circle_cutter = s3d.at(s3d.extrude("circular pocket cutter", s3d.circle(POCKET_RADIUS * 2), POCKET_DEPTH + CUTTER_EXTRA), z=BASE_THICKNESS - POCKET_DEPTH - CUTTER_EXTRA / 2)
s3d.cut(base, rect_cutter, circle_cutter)
vertical_bar = s3d.at(s3d.box("vertical bar", FRAME_WIDTH, BASE_LENGTH, FRAME_THICKNESS), z=BASE_THICKNESS)
horizontal_bar = s3d.at(s3d.box("horizontal bar", BASE_LENGTH, FRAME_WIDTH, FRAME_THICKNESS), z=BASE_THICKNESS + FRAME_THICKNESS)
s3d.join(base, vertical_bar, horizontal_bar)
s3d.chamfer(base, CHAMFER_DISTANCE)
