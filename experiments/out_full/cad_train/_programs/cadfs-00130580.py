import sand3d as s3d

HALF_WIDTH = 38.1
BODY_LENGTH = 50.8
BASE_HEIGHT = 25.4
RIDGE_HEIGHT = 50.8
RIDGE_HALF_WIDTH = 12.7
NOTCH_LEFT = -12.7
NOTCH_RIGHT = 6.35
NOTCH_START = 12.7
NOTCH_END = 38.1
NOTCH_FLOOR = 38.1

body = s3d.extrude("ParametricBody", s3d.poly([(-HALF_WIDTH, 0), (HALF_WIDTH, 0), (HALF_WIDTH, BASE_HEIGHT), (RIDGE_HALF_WIDTH, RIDGE_HEIGHT), (-RIDGE_HALF_WIDTH, RIDGE_HEIGHT), (-HALF_WIDTH, BASE_HEIGHT)]), BODY_LENGTH, on=s3d.Frame((0, -BODY_LENGTH / 2, 0), normal=(0, 1, 0), up=(0, 0, 1)))
notch_width = NOTCH_RIGHT - NOTCH_LEFT
notch_length = NOTCH_END - NOTCH_START
notch_height = RIDGE_HEIGHT - NOTCH_FLOOR + RIDGE_HEIGHT
cutter = s3d.at(s3d.box("CentralNotchCutter", notch_width, notch_length, notch_height), x=(NOTCH_LEFT + NOTCH_RIGHT) / 2, y=(NOTCH_START + NOTCH_END) / 2 - BODY_LENGTH / 2, z=NOTCH_FLOOR)
s3d.cut(body, cutter)