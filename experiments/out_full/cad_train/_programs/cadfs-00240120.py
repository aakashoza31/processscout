import sand3d as s3d
LEFT_OUTER = -29.56
LEFT_INNER = -16.9
RIGHT_INNER = 11.6
RIGHT_OUTER = 27.62
FRONT_Y = -28.8
ARM_START_Y = -22.68
BACK_Y = 50.49
ARM_FRONT_Y = -16.56
DEPTH = 25.0
LEFT_FLARE_X = -36.42
RIGHT_FLARE_X = 35.92
LEFT_BASE_X = -22.7
RIGHT_BASE_X = 19.31
X_CENTER = (LEFT_FLARE_X + RIGHT_FLARE_X) / 2
Y_CENTER = (FRONT_Y + BACK_Y) / 2

left_arm = s3d.at(s3d.box("Left arm", LEFT_INNER - LEFT_OUTER, BACK_Y - ARM_START_Y, DEPTH), x=(LEFT_OUTER + LEFT_INNER) / 2 - X_CENTER, y=(ARM_START_Y + BACK_Y) / 2 - Y_CENTER)
right_arm = s3d.at(s3d.box("Right arm", RIGHT_OUTER - RIGHT_INNER, BACK_Y - ARM_START_Y, DEPTH), x=(RIGHT_INNER + RIGHT_OUTER) / 2 - X_CENTER, y=(ARM_START_Y + BACK_Y) / 2 - Y_CENTER)
bridge = s3d.at(s3d.box("Back bridge", RIGHT_OUTER - LEFT_OUTER, BACK_Y - ARM_START_Y, DEPTH), x=(LEFT_OUTER + RIGHT_OUTER) / 2 - X_CENTER, y=(ARM_START_Y + BACK_Y) / 2 - Y_CENTER)
left_flare = s3d.extrude("Left flare", s3d.poly([(LEFT_BASE_X - X_CENTER, FRONT_Y - Y_CENTER), (LEFT_FLARE_X - X_CENTER, ARM_START_Y - Y_CENTER), (LEFT_BASE_X - X_CENTER, ARM_START_Y - Y_CENTER)]), DEPTH)
right_flare = s3d.extrude("Right flare", s3d.poly([(RIGHT_BASE_X - X_CENTER, FRONT_Y - Y_CENTER), (RIGHT_BASE_X - X_CENTER, ARM_START_Y - Y_CENTER), (RIGHT_FLARE_X - X_CENTER, ARM_START_Y - Y_CENTER)]), DEPTH)
base = s3d.join(left_arm, right_arm, bridge, left_flare, right_flare)