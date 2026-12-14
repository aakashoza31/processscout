import sand3d as s3d

FRAME_WIDTH = 1295.4
FRAME_LENGTH = 2454.275
FRAME_DEPTH = 168.275
LEFT_X = -952.5
RIGHT_X = 342.9
LEFT_RAIL_WIDTH = 31.75
RIGHT_RAIL_WIDTH = 31.75
END_RAIL_THICKNESS = 31.75
MULLION_LEFT = -31.75
MULLION_RIGHT = 31.75
STEP_DEPTH = 46.0375
INNER_STEP = 12.7
CENTER_PROFILE_TOP = 111.125

X_SHIFT = FRAME_WIDTH / 2 - 342.9
Y_SHIFT = -FRAME_DEPTH / 2
left = s3d.at(s3d.box("Left outer rail", LEFT_RAIL_WIDTH, FRAME_DEPTH, FRAME_LENGTH), x=LEFT_X + LEFT_RAIL_WIDTH / 2 + X_SHIFT)
right = s3d.at(s3d.box("Right outer rail", RIGHT_RAIL_WIDTH, FRAME_DEPTH, FRAME_LENGTH), x=RIGHT_X - RIGHT_RAIL_WIDTH / 2 + X_SHIFT)
center = s3d.at(s3d.box("Center mullion", MULLION_RIGHT - MULLION_LEFT, CENTER_PROFILE_TOP - STEP_DEPTH + 0.5, FRAME_LENGTH), x=(MULLION_LEFT + MULLION_RIGHT) / 2 + X_SHIFT, y=(STEP_DEPTH + CENTER_PROFILE_TOP) / 2 + Y_SHIFT + 0.25)
lower_profile = s3d.at(s3d.box("Center lower profile", 19.05 * 2, STEP_DEPTH, FRAME_LENGTH), x=X_SHIFT, y=STEP_DEPTH / 2 + Y_SHIFT)
inner_left = LEFT_X + LEFT_RAIL_WIDTH
inner_right = RIGHT_X - RIGHT_RAIL_WIDTH
lower = s3d.at(s3d.box("Lower end rail", inner_right - inner_left + 2, FRAME_DEPTH, END_RAIL_THICKNESS), x=(inner_left + inner_right) / 2 + X_SHIFT)
upper = s3d.at(s3d.box("Upper end rail", inner_right - inner_left + 2, FRAME_DEPTH, END_RAIL_THICKNESS), x=(inner_left + inner_right) / 2 + X_SHIFT, z=FRAME_LENGTH - END_RAIL_THICKNESS)
s3d.join(left, right, center, lower_profile, lower, upper)