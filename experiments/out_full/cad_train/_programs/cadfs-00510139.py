import sand3d as s3d
import math

LEFT_X = -34.0
RIGHT_X = 26.0
TOP_Y = 5.87
BOTTOM_Y = -5.94
DEPTH = 25
LEFT_ARC_MID_X = -40.92
RIGHT_ARC_MID_X = 34.13
CENTER_Y = (TOP_Y + BOTTOM_Y) / 2
LEFT_ARC_RADIUS = LEFT_X - LEFT_ARC_MID_X
RIGHT_ARC_RADIUS = RIGHT_ARC_MID_X - RIGHT_X
LEFT_ALPHA = math.degrees(math.asin((TOP_Y - CENTER_Y) / LEFT_ARC_RADIUS))
RIGHT_ALPHA = math.degrees(math.asin((TOP_Y - CENTER_Y) / RIGHT_ARC_RADIUS))
X_SHIFT = -(LEFT_ARC_MID_X + RIGHT_ARC_MID_X) / 2
Y_SHIFT = -CENTER_Y

profile = s3d.poly([
    (LEFT_X + X_SHIFT, TOP_Y + Y_SHIFT),
    (RIGHT_X + X_SHIFT, TOP_Y + Y_SHIFT),
    s3d.arc(center=(RIGHT_X + X_SHIFT, CENTER_Y + Y_SHIFT), r=RIGHT_ARC_RADIUS, start=RIGHT_ALPHA, end=-RIGHT_ALPHA),
    (LEFT_X + X_SHIFT, BOTTOM_Y + Y_SHIFT),
    s3d.arc(center=(LEFT_X + X_SHIFT, CENTER_Y + Y_SHIFT), r=LEFT_ARC_RADIUS, start=180 + LEFT_ALPHA, end=180 - LEFT_ALPHA),
])
part = s3d.extrude("ExtrudedSketch", profile, DEPTH)