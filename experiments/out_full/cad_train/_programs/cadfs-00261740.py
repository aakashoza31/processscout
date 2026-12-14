import sand3d as s3d

OUTER_LEFT = -71.92
OUTER_RIGHT = 78.08
OUTER_BOTTOM = -72.14
OUTER_TOP = 77.86
OUTER_HEIGHT = 50.0
WALL = 5.0
CUT_DEPTH = 45.0
CAVITY_LEFT = -66.92
CAVITY_INNER_LEFT = 0.578
CAVITY_RIGHT_INNER = 5.58
CAVITY_RIGHT = 73.08
CAVITY_BOTTOM = -67.14
CAVITY_INNER_BOTTOM = 0.36
CAVITY_TOP_INNER = 5.36
CAVITY_TOP = 72.86

body = s3d.box("Tray", OUTER_RIGHT - OUTER_LEFT, OUTER_TOP - OUTER_BOTTOM, OUTER_HEIGHT)
center_x = (OUTER_LEFT + OUTER_RIGHT) / 2
center_y = (OUTER_BOTTOM + OUTER_TOP) / 2
left_tool = s3d.box("left lower cavity", CAVITY_INNER_LEFT - CAVITY_LEFT, CAVITY_INNER_BOTTOM - CAVITY_BOTTOM, CUT_DEPTH)
left_tool = s3d.at(left_tool, x=(CAVITY_LEFT + CAVITY_INNER_LEFT) / 2 - center_x, y=(CAVITY_BOTTOM + CAVITY_INNER_BOTTOM) / 2 - center_y, z=OUTER_HEIGHT - CUT_DEPTH)
right_tool = s3d.box("right lower cavity", CAVITY_RIGHT - CAVITY_RIGHT_INNER, CAVITY_INNER_BOTTOM - CAVITY_BOTTOM, CUT_DEPTH)
right_tool = s3d.at(right_tool, x=(CAVITY_RIGHT_INNER + CAVITY_RIGHT) / 2 - center_x, y=(CAVITY_BOTTOM + CAVITY_INNER_BOTTOM) / 2 - center_y, z=OUTER_HEIGHT - CUT_DEPTH)
left_top_tool = s3d.box("left upper cavity", CAVITY_INNER_LEFT - CAVITY_LEFT, CAVITY_TOP - CAVITY_TOP_INNER, CUT_DEPTH)
left_top_tool = s3d.at(left_top_tool, x=(CAVITY_LEFT + CAVITY_INNER_LEFT) / 2 - center_x, y=(CAVITY_TOP_INNER + CAVITY_TOP) / 2 - center_y, z=OUTER_HEIGHT - CUT_DEPTH)
right_top_tool = s3d.box("right upper cavity", CAVITY_RIGHT - CAVITY_RIGHT_INNER, CAVITY_TOP - CAVITY_TOP_INNER, CUT_DEPTH)
right_top_tool = s3d.at(right_top_tool, x=(CAVITY_RIGHT_INNER + CAVITY_RIGHT) / 2 - center_x, y=(CAVITY_TOP_INNER + CAVITY_TOP) / 2 - center_y, z=OUTER_HEIGHT - CUT_DEPTH)
s3d.cut(body, left_tool, right_tool, left_top_tool, right_top_tool)