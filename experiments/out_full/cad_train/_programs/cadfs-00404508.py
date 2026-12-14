import sand3d as s3d

OUTER_WIDTH = 428.47
OUTER_HEIGHT = 1996.0
DEPTH = 50.52
RAIL_WIDTH = 65.17
TOP_BAR_HEIGHT = 91.24
BOTTOM_BAR_HEIGHT = 70.77
MIDDLE_BAR_HEIGHT = 70.77
MIDDLE_BAR_CENTER = 1024.31

right_rail_x = OUTER_WIDTH - RAIL_WIDTH
middle_bar_bottom = MIDDLE_BAR_CENTER - MIDDLE_BAR_HEIGHT / 2
middle_bar_top = MIDDLE_BAR_CENTER + MIDDLE_BAR_HEIGHT / 2
top_bar_y = OUTER_HEIGHT - TOP_BAR_HEIGHT

base = s3d.box("parametric_frame", RAIL_WIDTH, OUTER_HEIGHT, DEPTH)
base = s3d.at(base, x=-OUTER_WIDTH / 2 + RAIL_WIDTH / 2)
right_rail = s3d.at(s3d.box("right_rail", RAIL_WIDTH, OUTER_HEIGHT, DEPTH), x=OUTER_WIDTH / 2 - RAIL_WIDTH / 2)
bottom_bar = s3d.at(s3d.box("bottom_bar", right_rail_x - RAIL_WIDTH, BOTTOM_BAR_HEIGHT, DEPTH), y=BOTTOM_BAR_HEIGHT / 2 - OUTER_HEIGHT / 2)
middle_bar = s3d.at(s3d.box("middle_bar", right_rail_x - RAIL_WIDTH, MIDDLE_BAR_HEIGHT, DEPTH), y=MIDDLE_BAR_CENTER - OUTER_HEIGHT / 2)
top_bar = s3d.at(s3d.box("top_bar", right_rail_x - RAIL_WIDTH, TOP_BAR_HEIGHT, DEPTH), y=top_bar_y + TOP_BAR_HEIGHT / 2 - OUTER_HEIGHT / 2)
s3d.join(base, right_rail, bottom_bar, middle_bar, top_bar)