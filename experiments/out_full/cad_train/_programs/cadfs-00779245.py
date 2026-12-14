import sand3d as s3d

PLATE_HALF_WIDTH = 38.1
PLATE_HALF_DEPTH = 25.4
PLATE_THICKNESS = 1.5
TAB_HEIGHT = 2.0
TAB_EXTENSION = 2.0
TAB_INNER_LEFT = 19.1
TAB_INNER_RIGHT = 31.1
SIDE_INNER = 31.0
SIDE_OUTER = PLATE_HALF_WIDTH

plate = s3d.box("Plate", 2 * PLATE_HALF_WIDTH, 2 * PLATE_HALF_DEPTH, PLATE_THICKNESS)
tab_width = SIDE_OUTER - SIDE_INNER
upper_tab = s3d.box("Upper tab", tab_width, TAB_EXTENSION, TAB_HEIGHT)
upper_y = PLATE_HALF_DEPTH + TAB_EXTENSION / 2
upper_x = (SIDE_OUTER + SIDE_INNER) / 2
upper_left = s3d.at(s3d.copy(upper_tab), x=-upper_x, y=upper_y)
upper_right = s3d.at(upper_tab, x=upper_x, y=upper_y)
lower_width = TAB_INNER_RIGHT - TAB_INNER_LEFT
lower_tab = s3d.box("Lower tab", lower_width, TAB_EXTENSION, TAB_HEIGHT)
lower_y = -PLATE_HALF_DEPTH - TAB_EXTENSION / 2
lower_x = (TAB_INNER_LEFT + TAB_INNER_RIGHT) / 2
lower_left = s3d.at(s3d.copy(lower_tab), x=-lower_x, y=lower_y)
lower_right = s3d.at(lower_tab, x=lower_x, y=lower_y)
s3d.join(plate, upper_left, upper_right, lower_left, lower_right)