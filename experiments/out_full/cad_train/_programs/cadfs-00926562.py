import sand3d as s3d

PLATE_WIDTH = 75.0
PLATE_HEIGHT = PLATE_WIDTH
PLATE_DEPTH = 8.0
PLATE_Z = 15.0
CENTER_X = 37.03
CENTER_Y = 40.04
INNER_RADIUS_1 = 6.85
OUTER_RADIUS_1 = 11.15
INNER_RADIUS_2 = 17.48
OUTER_RADIUS_2 = 20.75
INNER_RADIUS_3 = 26.36
OUTER_RADIUS_3 = 32.21
BAR_Y_LOW = 37.5
BAR_Y_HIGH = 42.06
BAR_X_LOW = 34.53
BAR_X_HIGH = 39.15
TAB_WIDTH = 12.0
TAB_HEIGHT = 5.0
TAB_DEPTH = 15.0
BEVEL_WIDTH = 1.0

plate = s3d.box("plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH)
plate = s3d.at(plate, z=PLATE_Z)
for inner, outer in [(INNER_RADIUS_1, OUTER_RADIUS_1), (INNER_RADIUS_2, OUTER_RADIUS_2), (INNER_RADIUS_3, OUTER_RADIUS_3)]:
    ring_tool = s3d.tube("opening", 2 * outer, 2 * inner, PLATE_DEPTH + 2)
    ring_tool = s3d.at(ring_tool, x=CENTER_X - PLATE_WIDTH / 2, y=CENTER_Y - PLATE_HEIGHT / 2, z=PLATE_Z - 1)
    plate = s3d.cut(plate, ring_tool)

horizontal = s3d.box("horizontal crossbar", PLATE_WIDTH, BAR_Y_HIGH - BAR_Y_LOW, PLATE_DEPTH)
horizontal = s3d.at(horizontal, y=(BAR_Y_LOW + BAR_Y_HIGH) / 2 - PLATE_HEIGHT / 2, z=PLATE_Z)
vertical = s3d.box("vertical crossbar", BAR_X_HIGH - BAR_X_LOW, PLATE_HEIGHT, PLATE_DEPTH)
vertical = s3d.at(vertical, x=(BAR_X_LOW + BAR_X_HIGH) / 2 - PLATE_WIDTH / 2, z=PLATE_Z)
s3d.join(plate, horizontal, vertical)

tabs = s3d.box("rear tabs", TAB_WIDTH, TAB_HEIGHT, TAB_DEPTH)
tabs = s3d.at(tabs, x=(TAB_WIDTH - PLATE_WIDTH) / 2, y=(TAB_HEIGHT - PLATE_HEIGHT) / 2)
tab_right = s3d.transform(s3d.copy(tabs), x=PLATE_WIDTH - TAB_WIDTH)
s3d.join(plate, tabs, tab_right)
s3d.chamfer(plate, BEVEL_WIDTH, edges="top", angle=30)