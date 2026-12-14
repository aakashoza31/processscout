import sand3d as s3d

BASE_LENGTH = 70
BASE_WIDTH = 20
BASE_THICKNESS = 8
WEB_HEIGHT = 30
WEB_THICKNESS = 12
HOLE_DIAMETER = 3
HOLE_SPACING_X = 30
HOLE_SPACING_Y = 10
HOLE_ROWS = 2
HOLE_COLS = 2
RIB_HEIGHT = 5
RIB_WIDTH = 6
RIB_OFFSET_Y = 5
RIB_SPACING_X = 25
CHAMFER_DISTANCE = 2
DOVETAIL_DEPTH = 4
DOVETAIL_TOP_WIDTH = WEB_THICKNESS * 0.9
DOVETAIL_BOTTOM_WIDTH = WEB_THICKNESS * 0.5

body = s3d.extrude("MainBody", s3d.poly([(-35, -15), (35, -15), (35, 5), (23, 5), (23, 15), (-35, 15)]), BASE_THICKNESS)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="all")
dovetail = s3d.extrude("DovetailCutter", s3d.poly([(26, 0), (32, 0), (34.4, 4), (23.6, 4)]), BASE_THICKNESS)
s3d.at(dovetail, z=BASE_THICKNESS - DOVETAIL_DEPTH)
s3d.cut(body, dovetail)
s3d.hole(body, HOLE_DIAMETER, on=(-20, -10))