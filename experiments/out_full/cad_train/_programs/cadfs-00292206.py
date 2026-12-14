import sand3d as s3d

HALF_WIDTH = 45.08
BOTTOM_Y = -62.17
TOP_Y = 87.83
CORNER_RADIUS = 5.9
BODY_DEPTH = 25.0
FRONT_RECESS_DEPTH = 4.0
SCREEN_HALF_WIDTH = 30.0
SCREEN_BOTTOM_Y = 19.93
SCREEN_TOP_Y = 79.93
BUTTON_RADIUS = 5.0
BUTTON_HEIGHT = 4.0
Y_CENTER = (TOP_Y + BOTTOM_Y) / 2

body = s3d.extrude("Handheld housing", s3d.rect(2 * HALF_WIDTH, TOP_Y - BOTTOM_Y, r=CORNER_RADIUS), BODY_DEPTH)
screen = s3d.at(s3d.box("Screen recess", 2 * SCREEN_HALF_WIDTH, SCREEN_TOP_Y - SCREEN_BOTTOM_Y, FRONT_RECESS_DEPTH + 1), y=(SCREEN_TOP_Y + SCREEN_BOTTOM_Y) / 2 - Y_CENTER, z=BODY_DEPTH - FRONT_RECESS_DEPTH)
body = s3d.cut(body, screen)

controls = s3d.at(s3d.cylinder("Front controls", 2 * BUTTON_RADIUS, BUTTON_HEIGHT), on=[s3d.Frame((31.09, 6.56 - Y_CENTER, BODY_DEPTH)), s3d.Frame((17.01, -Y_CENTER, BODY_DEPTH))])
body = s3d.join(body, controls)

dpad_center_x = -29.21
dpad = s3d.extrude("D-pad", s3d.poly([(dpad_center_x - 9, -3), (dpad_center_x - 9, 3), (dpad_center_x - 3, 3), (dpad_center_x - 3, 9), (dpad_center_x + 3, 9), (dpad_center_x + 3, 3), (dpad_center_x + 9, 3), (dpad_center_x + 9, -3), (dpad_center_x + 3, -3), (dpad_center_x + 3, -9), (dpad_center_x - 3, -9), (dpad_center_x - 3, -3)]), 2)
dpad = s3d.at(dpad, z=BODY_DEPTH)
body = s3d.join(body, dpad)

SLOT_LENGTH = 14.0
SLOT_WIDTH = 1.0
SLOT_SPACING = 3.416
SLOT_COUNT = 5
slot = s3d.box("Rear slots", SLOT_LENGTH, SLOT_WIDTH, 4.0)
slot = s3d.at(slot, z=-1.0, rz=-45.0)
slot_frames = s3d.grid(SLOT_COUNT, 1, SLOT_SPACING, 0, on=s3d.Frame((30.267, -52.09 - Y_CENTER, 0)).turn(rz=220))
slot = s3d.at(slot, on=slot_frames)
body = s3d.cut(body, slot)
