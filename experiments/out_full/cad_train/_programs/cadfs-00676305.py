import sand3d as s3d

HALF_SPAN = 3657.6
OUTER_SIZE = 2 * HALF_SPAN
BASE_RAIL_WIDTH = 152.4
INNER_EDGE = HALF_SPAN - BASE_RAIL_WIDTH
BASE_HEIGHT = 152.4
RIM_INSET = 127.0
RIM_HEIGHT = 139.7
RIM_WIDTH = 127.0
CROSS_WIDTH = 152.4
OPENING_X_MIN = 2032.0
OPENING_X_MAX = 3086.1
OPENING_Y_MIN = -101.6
OPENING_Y_MAX = 152.4
OPENING_DEPTH = 284.48

frame = s3d.box("frame", OUTER_SIZE, BASE_RAIL_WIDTH, BASE_HEIGHT)
frame = s3d.at(frame, y=-HALF_SPAN + BASE_RAIL_WIDTH / 2)
frame = s3d.join(frame, s3d.at(s3d.box("north rail", OUTER_SIZE, BASE_RAIL_WIDTH, BASE_HEIGHT), y=HALF_SPAN - BASE_RAIL_WIDTH / 2))
frame = s3d.join(frame, s3d.at(s3d.box("west rail", BASE_RAIL_WIDTH, 2 * INNER_EDGE, BASE_HEIGHT), x=-HALF_SPAN + BASE_RAIL_WIDTH / 2))
frame = s3d.join(frame, s3d.at(s3d.box("east rail", BASE_RAIL_WIDTH, 2 * INNER_EDGE, BASE_HEIGHT), x=HALF_SPAN - BASE_RAIL_WIDTH / 2))
frame = s3d.join(frame, s3d.box("cross-member", OUTER_SIZE, CROSS_WIDTH, BASE_HEIGHT))

rim_z = BASE_HEIGHT
rim = s3d.at(s3d.box("south rim", 2 * INNER_EDGE, RIM_WIDTH, RIM_HEIGHT), y=-INNER_EDGE + RIM_WIDTH / 2, z=rim_z)
rim = s3d.join(rim, s3d.at(s3d.box("north rim", 2 * INNER_EDGE, RIM_WIDTH, RIM_HEIGHT), y=INNER_EDGE - RIM_WIDTH / 2, z=rim_z))
rim = s3d.join(rim, s3d.at(s3d.box("west rim", RIM_WIDTH, 2 * INNER_EDGE, RIM_HEIGHT), x=-INNER_EDGE + RIM_WIDTH / 2, z=rim_z))
rim = s3d.join(rim, s3d.at(s3d.box("east rim", RIM_WIDTH, 2 * INNER_EDGE, RIM_HEIGHT), x=INNER_EDGE - RIM_WIDTH / 2, z=rim_z))
rim = s3d.join(rim, s3d.at(s3d.box("cross rim", 2 * INNER_EDGE, RIM_WIDTH, RIM_HEIGHT), z=rim_z))
frame = s3d.join(frame, rim)

opening = s3d.at(s3d.box("opening cutter", OPENING_X_MAX - OPENING_X_MIN, OPENING_Y_MAX - OPENING_Y_MIN, OPENING_DEPTH + 1), x=(OPENING_X_MIN + OPENING_X_MAX) / 2, y=(OPENING_Y_MIN + OPENING_Y_MAX) / 2, z=(OPENING_DEPTH - 1) / 2)
s3d.cut(frame, opening)