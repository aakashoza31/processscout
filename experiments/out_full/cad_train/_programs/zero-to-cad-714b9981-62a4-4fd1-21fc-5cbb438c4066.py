import sand3d as s3d

BASE_SIZE = 80.0
BASE_THICKNESS = 10.0
INSERT_RADIUS = 15.0
INSERT_HEIGHT = 20.0
HOLE_DIAMETER = 12.0
HOLE_OFFSET = 20.0
TAB_WIDTH = 20.0
TAB_LENGTH = 10.0
TAB_HEIGHT = 5.0
RIB_THICKNESS = 4.0
RIB_SPACING = 20.0
CHAMFER_DISTANCE = 0.5
CHAMFER_ANGLE = 20.0

body = s3d.box("body", BASE_SIZE, BASE_SIZE, BASE_THICKNESS)
boss = s3d.at(s3d.cylinder("insert", INSERT_RADIUS * 2, INSERT_HEIGHT), z=BASE_THICKNESS)
s3d.join(body, boss)
s3d.hole(body, HOLE_DIAMETER, on=[(HOLE_OFFSET, HOLE_OFFSET), (-HOLE_OFFSET, -HOLE_OFFSET)])
tab = s3d.box("tab", TAB_LENGTH, TAB_WIDTH, TAB_HEIGHT)
north = s3d.at(s3d.copy(tab), y=BASE_SIZE / 2 + TAB_LENGTH / 2)
south = s3d.at(s3d.copy(tab), y=-BASE_SIZE / 2 - TAB_LENGTH / 2)
east = s3d.at(s3d.copy(tab), x=BASE_SIZE / 2 + TAB_LENGTH / 2)
west = s3d.at(tab, x=-BASE_SIZE / 2 - TAB_LENGTH / 2)
s3d.join(body, north, south, east, west)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="all")