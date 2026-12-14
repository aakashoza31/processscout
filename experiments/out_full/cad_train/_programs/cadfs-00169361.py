import sand3d as s3d

CYLINDER_RADIUS = 250
CYLINDER_CENTER_Y = -15.92
CYLINDER_DEPTH = 600
TAB_INNER_X = 45
TAB_OUTER_X = 65
TAB_BOTTOM_Z = 150
TAB_TOP_Z = 600
TAB_DEPTH = 300

body = s3d.cylinder("Body", 2 * CYLINDER_RADIUS, CYLINDER_DEPTH)
body = s3d.at(body, y=CYLINDER_CENTER_Y)
right_tab = s3d.box("right tab", TAB_OUTER_X - TAB_INNER_X, TAB_DEPTH, TAB_TOP_Z - TAB_BOTTOM_Z)
right_tab = s3d.at(right_tab, x=(TAB_INNER_X + TAB_OUTER_X) / 2, y=-TAB_DEPTH / 2, z=TAB_BOTTOM_Z)
left_tab = s3d.box("left tab", TAB_OUTER_X - TAB_INNER_X, TAB_DEPTH, TAB_TOP_Z - TAB_BOTTOM_Z)
left_tab = s3d.at(left_tab, x=-(TAB_INNER_X + TAB_OUTER_X) / 2, y=-TAB_DEPTH / 2, z=TAB_BOTTOM_Z)
body = s3d.join(body, right_tab, left_tab)
body = s3d.at(body, y=-CYLINDER_CENTER_Y)