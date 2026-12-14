import sand3d as s3d
OUTER_WIDTH = 100.0
OUTER_DEPTH = 100.0
CORNER_RADIUS = 5.0
LENGTH = 1750.5
WINDOW_WIDTH = 80.0
WINDOW_BOTTOM = 935.5
WINDOW_TOP = 1740.5
WINDOW_LENGTH = WINDOW_TOP - WINDOW_BOTTOM
WALL_CUT_DEPTH = 25.0
SIDE_WINDOW_WIDTH = 50.0
SIDE_WINDOW_HEIGHT = 40.0
SIDE_WINDOW_LOWER_Z = 995.5
SIDE_WINDOW_UPPER_Z = 1645.5
SMALL_RECESS_WIDTH = 20.0
SMALL_RECESS_HEIGHT = 50.0
SMALL_RECESS_Z = 200.0
REINFORCEMENT_DEPTH = 20.0
REINFORCEMENT_OFFSET = 25.0
body = s3d.extrude("body", s3d.rect(OUTER_WIDTH, OUTER_DEPTH, r=CORNER_RADIUS), LENGTH)
window = s3d.at(s3d.extrude("window_tool", s3d.rect(WINDOW_WIDTH, WALL_CUT_DEPTH + 4.0, r=CORNER_RADIUS), WINDOW_LENGTH), y=OUTER_DEPTH / 2.0 - WALL_CUT_DEPTH / 2.0, z=WINDOW_BOTTOM)
body = s3d.cut(body, window)
side_window = s3d.extrude("side_window_tool", s3d.rect(WALL_CUT_DEPTH + 4.0, SIDE_WINDOW_WIDTH, r=CORNER_RADIUS), SIDE_WINDOW_HEIGHT)
side_tools = s3d.at(side_window, x=OUTER_WIDTH / 2.0 - WALL_CUT_DEPTH / 2.0, z=SIDE_WINDOW_LOWER_Z)
side_tools = s3d.join(side_tools, s3d.at(s3d.copy(side_window), x=OUTER_WIDTH / 2.0 - WALL_CUT_DEPTH / 2.0, z=SIDE_WINDOW_UPPER_Z))
side_tools = s3d.join(side_tools, s3d.at(s3d.copy(side_window), x=-(OUTER_WIDTH / 2.0 - WALL_CUT_DEPTH / 2.0), z=SIDE_WINDOW_LOWER_Z))
side_tools = s3d.join(side_tools, s3d.at(s3d.copy(side_window), x=-(OUTER_WIDTH / 2.0 - WALL_CUT_DEPTH / 2.0), z=SIDE_WINDOW_UPPER_Z))
body = s3d.cut(body, side_tools)
recess = s3d.at(s3d.extrude("recess_tool", s3d.rect(SMALL_RECESS_WIDTH, WALL_CUT_DEPTH + 4.0, r=CORNER_RADIUS), SMALL_RECESS_HEIGHT), y=OUTER_DEPTH / 2.0 - WALL_CUT_DEPTH / 2.0, z=SMALL_RECESS_Z)
body = s3d.cut(body, recess)
reinforcement = s3d.at(s3d.extrude("reinforcement", s3d.rect(OUTER_WIDTH - 10.0, REINFORCEMENT_DEPTH, r=CORNER_RADIUS), WINDOW_BOTTOM), y=OUTER_DEPTH / 2.0 + REINFORCEMENT_OFFSET, z=0)
body = s3d.join(body, reinforcement)
