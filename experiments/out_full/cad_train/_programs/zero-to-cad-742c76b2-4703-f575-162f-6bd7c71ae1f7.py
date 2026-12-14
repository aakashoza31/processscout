import sand3d as s3d
import math

BASE_WIDTH = 80.0
BASE_DEPTH = 30.0
BASE_HEIGHT = 5.0
BASE_CORNER_RADIUS = 2.0
TAB_WIDTH = 48.0
TAB_LENGTH = 20.0
VGROOVE_WIDTH = 8.0
VGROOVE_DEPTH = 2.0
HOLE_DIAMETER = 4.0
COUNTERSINK_DIAMETER = 6.0
COUNTERSINK_ANGLE = 90.0
CHAMFER_DISTANCE = 1.0

part = s3d.extrude("part", s3d.poly([(-BASE_WIDTH / 2, -BASE_DEPTH / 2), (BASE_WIDTH / 2, -BASE_DEPTH / 2), (BASE_WIDTH / 2, BASE_DEPTH / 2), (TAB_WIDTH / 2, BASE_DEPTH / 2), (TAB_WIDTH / 2, BASE_DEPTH / 2 + TAB_LENGTH), (-TAB_WIDTH / 2, BASE_DEPTH / 2 + TAB_LENGTH), (-BASE_WIDTH / 2, BASE_DEPTH / 2)]), BASE_HEIGHT)
s3d.chamfer(part, CHAMFER_DISTANCE, edges="top bottom side", angle=10)
groove_y = BASE_DEPTH / 2 + TAB_LENGTH / 2
groove = s3d.extrude("v_groove", s3d.poly([(-VGROOVE_WIDTH / 2, groove_y), (0, groove_y - VGROOVE_DEPTH), (VGROOVE_WIDTH / 2, groove_y)]), BASE_HEIGHT + CHAMFER_DISTANCE)
groove = s3d.at(groove, z=BASE_HEIGHT - VGROOVE_DEPTH)
s3d.cut(part, groove)
hole_y = BASE_DEPTH / 2 + TAB_LENGTH - 5
s3d.hole(part, HOLE_DIAMETER, on=(0, hole_y), csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))