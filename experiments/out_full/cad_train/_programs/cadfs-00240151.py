import sand3d as s3d

HALF_LENGTH = 1219.2
BAR_LENGTH = 2 * HALF_LENGTH
BAR_WIDTH = 2 * 9.525
BAR_DEPTH = 101.6
CUT_DEPTH = 25.4
UPPER_CUT_HEIGHT = 50.8
LOWER_CUT_HEIGHT = 38.1
CENTER_CUT_HALF_WIDTH = 9.525
OUTER_CUT_WIDTH = 19.05
OUTER_CUT_LEFT = 442.9125
OUTER_CUT_RIGHT = 895.35
LOWER_CUT_LEFT = 571.5
LOWER_CUT_RIGHT = 609.6
OVERRUN = 0.01

bar = s3d.box("long_bar", BAR_LENGTH, BAR_WIDTH, BAR_DEPTH)
bar = s3d.at(bar, z=-BAR_DEPTH)
# Front side of the original bar is y=-BAR_WIDTH; cuts are shallow in y.
cut_center_y = -BAR_WIDTH + CUT_DEPTH / 2
center_tool = s3d.box("center_upper_cut", 2 * CENTER_CUT_HALF_WIDTH, CUT_DEPTH + OVERRUN, UPPER_CUT_HEIGHT + OVERRUN)
center_tool = s3d.at(center_tool, y=cut_center_y, z=-UPPER_CUT_HEIGHT / 2)
s3d.cut(bar, center_tool)
outer_tool = s3d.box("outer_upper_cut", OUTER_CUT_WIDTH, CUT_DEPTH + OVERRUN, UPPER_CUT_HEIGHT + OVERRUN)
outer_frames = [s3d.Frame((x, cut_center_y, -UPPER_CUT_HEIGHT / 2)) for x in (OUTER_CUT_LEFT + OUTER_CUT_WIDTH / 2, -OUTER_CUT_LEFT - OUTER_CUT_WIDTH / 2, OUTER_CUT_RIGHT + OUTER_CUT_WIDTH / 2, -OUTER_CUT_RIGHT - OUTER_CUT_WIDTH / 2)]
outer_tools = s3d.at(outer_tool, on=outer_frames)
s3d.cut(bar, outer_tools)
lower_cut_width = LOWER_CUT_RIGHT - LOWER_CUT_LEFT
lower_tool = s3d.box("lower_cut", lower_cut_width, CUT_DEPTH + OVERRUN, LOWER_CUT_HEIGHT + OVERRUN)
lower_frames = [s3d.Frame((x, cut_center_y, -BAR_DEPTH - LOWER_CUT_HEIGHT / 2)) for x in (LOWER_CUT_LEFT + lower_cut_width / 2, -LOWER_CUT_LEFT - lower_cut_width / 2)]
lower_tools = s3d.at(lower_tool, on=lower_frames)
s3d.cut(bar, lower_tools)