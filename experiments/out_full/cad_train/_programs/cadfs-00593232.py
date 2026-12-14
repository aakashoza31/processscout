import sand3d as s3d

OUTER_RADIUS = 5.5
INNER_RADIUS = 2.5
BASE_HEIGHT = 3.0
FLOOR_THICKNESS = 1.0
TAB_HALF_WIDTH = 0.75
TAB_Y_MIN = 2.5
TAB_Y_MAX = 3.5
TAB_HEIGHT = 6.18
HOLE_RADIUS = 0.5
HOLE_HEIGHT = 5.3

base = s3d.cone("Base", 2 * OUTER_RADIUS, BASE_HEIGHT, d2=2 * INNER_RADIUS)
cavity = s3d.at(s3d.cylinder("Cavity", 2 * INNER_RADIUS, BASE_HEIGHT - FLOOR_THICKNESS), z=FLOOR_THICKNESS)
s3d.cut(base, cavity)
tab = s3d.at(s3d.box("Tab", 2 * TAB_HALF_WIDTH, TAB_Y_MAX - TAB_Y_MIN, TAB_HEIGHT), y=(TAB_Y_MIN + TAB_Y_MAX) / 2)
s3d.join(base, tab)
hole_tool = s3d.at(s3d.cylinder("Tab hole cutter", 2 * HOLE_RADIUS, TAB_Y_MAX - TAB_Y_MIN + 2), x=0, y=(TAB_Y_MIN + TAB_Y_MAX) / 2, z=HOLE_HEIGHT, rx=90)
s3d.cut(base, hole_tool)