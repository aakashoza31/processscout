import sand3d as s3d

PART_WIDTH = 31.45 - (-19.35)
PART_DEPTH = 12.89 - (-12.51)
BASE_HEIGHT = 25.4
RIM_HEIGHT = 12.7
LEFT_X = -19.35
RIGHT_X = 31.45
FRONT_Y = -12.51
BACK_Y = 12.89
LEFT_RIM_X = -15.87
RIGHT_RIM_X = 27.0
UPPER_INNER_Y = 9.65
LOWER_INNER_Y = -9.65

base = s3d.box("Base", PART_WIDTH, PART_DEPTH, BASE_HEIGHT)
left_rim = s3d.at(s3d.box("LeftRim", LEFT_RIM_X - LEFT_X, PART_DEPTH, RIM_HEIGHT), x=(LEFT_X + LEFT_RIM_X) / 2 - (LEFT_X + RIGHT_X) / 2, z=BASE_HEIGHT)
top_rim = s3d.at(s3d.box("TopRim", PART_WIDTH, BACK_Y - UPPER_INNER_Y, RIM_HEIGHT), y=(UPPER_INNER_Y + BACK_Y) / 2 - (FRONT_Y + BACK_Y) / 2, z=BASE_HEIGHT)
bottom_rim = s3d.at(s3d.box("BottomRim", PART_WIDTH, LOWER_INNER_Y - FRONT_Y, RIM_HEIGHT), y=(FRONT_Y + LOWER_INNER_Y) / 2 - (FRONT_Y + BACK_Y) / 2, z=BASE_HEIGHT)
right_rim = s3d.at(s3d.box("RightRim", RIGHT_X - RIGHT_RIM_X, PART_DEPTH, RIM_HEIGHT), x=(RIGHT_RIM_X + RIGHT_X) / 2 - (LEFT_X + RIGHT_X) / 2, z=BASE_HEIGHT)
base = s3d.join(base, left_rim, top_rim, bottom_rim, right_rim)