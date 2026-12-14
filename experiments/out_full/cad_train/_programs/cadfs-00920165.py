import sand3d as s3d
OUTER_RADIUS = 76.2
INNER_RADIUS = 66.04
WALL_HEIGHT = 76.2
BASE_Z = 25.4
WALL_THICKNESS = OUTER_RADIUS - INNER_RADIUS
WINDOW_WIDTH = 30.48
WINDOW_HEIGHT = 30.48
WINDOW_BOTTOM_Z = BASE_Z
WINDOW_CENTER_X = 7.78
OUTER_CENTER_X = 7.78
OUTER_CENTER_Y = 21.8
HEX_VERTEX_COUNT = 6
outer = s3d.extrude("HexagonalHousing", s3d.polygon(HEX_VERTEX_COUNT, OUTER_RADIUS * 2), WALL_HEIGHT, on=s3d.Frame((OUTER_CENTER_X, OUTER_CENTER_Y, BASE_Z)).turn(rz=30))
inner = s3d.extrude("Interior", s3d.polygon(HEX_VERTEX_COUNT, INNER_RADIUS * 2), WALL_HEIGHT, on=s3d.Frame((OUTER_CENTER_X, OUTER_CENTER_Y, BASE_Z)).turn(rz=30))
s3d.cut(outer, inner)
window_center_y = OUTER_CENTER_Y - OUTER_RADIUS + WALL_THICKNESS / 2
cutter_depth = WALL_THICKNESS + 2
window = s3d.at(s3d.box("SideWindowCutter", WINDOW_WIDTH, cutter_depth, WINDOW_HEIGHT), x=WINDOW_CENTER_X, y=window_center_y, z=BASE_Z)
s3d.cut(outer, window)