import sand3d as s3d

HALF_WIDTH = 692.94
HALF_HEIGHT = 356.39
DEPTH = 19.05
SIDE_INNER_X = 357.98
SIDE_OUTER_X = 642.14
CENTER_HALF_WIDTH = 313.53
TOP_ROW_TOP = 305.59
TOP_ROW_BOTTOM = 173.83
MIDDLE_ROW_TOP = 123.03
MIDDLE_ROW_BOTTOM = -59.53
LOWER_ROW_TOP = -110.33
LOWER_ROW_BOTTOM = -292.89

panel = s3d.box("Panel", 2 * HALF_WIDTH, 2 * HALF_HEIGHT, DEPTH)
upper_side_height = TOP_ROW_TOP - TOP_ROW_BOTTOM
middle_side_height = MIDDLE_ROW_TOP - MIDDLE_ROW_BOTTOM
lower_side_height = LOWER_ROW_TOP - LOWER_ROW_BOTTOM
side_width = SIDE_OUTER_X - SIDE_INNER_X
upper_center_height = upper_side_height
lower_center_height = MIDDLE_ROW_TOP - LOWER_ROW_BOTTOM

upper_side_tool = s3d.at(s3d.box("upper_side_opening", side_width, upper_side_height, 2 * DEPTH), x=(SIDE_INNER_X + SIDE_OUTER_X) / 2, y=(TOP_ROW_BOTTOM + TOP_ROW_TOP) / 2)
upper_side_tools = [upper_side_tool, s3d.transform(s3d.copy(upper_side_tool), mirror="x")]
middle_side_tool = s3d.at(s3d.box("middle_side_opening", side_width, middle_side_height, 2 * DEPTH), x=(SIDE_INNER_X + SIDE_OUTER_X) / 2, y=(MIDDLE_ROW_BOTTOM + MIDDLE_ROW_TOP) / 2)
middle_side_tools = [middle_side_tool, s3d.transform(s3d.copy(middle_side_tool), mirror="x")]
lower_side_tool = s3d.at(s3d.box("lower_side_opening", side_width, lower_side_height, 2 * DEPTH), x=(SIDE_INNER_X + SIDE_OUTER_X) / 2, y=(LOWER_ROW_BOTTOM + LOWER_ROW_TOP) / 2)
lower_side_tools = [lower_side_tool, s3d.transform(s3d.copy(lower_side_tool), mirror="x")]
upper_center_tool = s3d.at(s3d.box("upper_center_opening", 2 * CENTER_HALF_WIDTH, upper_center_height, 2 * DEPTH), y=(TOP_ROW_BOTTOM + TOP_ROW_TOP) / 2)
lower_center_tool = s3d.at(s3d.box("lower_center_opening", 2 * CENTER_HALF_WIDTH, lower_center_height, 2 * DEPTH), y=(LOWER_ROW_BOTTOM + MIDDLE_ROW_TOP) / 2)
s3d.cut(panel, upper_side_tools, middle_side_tools, lower_side_tools, upper_center_tool, lower_center_tool)