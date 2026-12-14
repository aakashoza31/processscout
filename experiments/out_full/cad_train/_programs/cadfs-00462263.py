import sand3d as s3d
import math

RIGHT_LOWER_X = 46.96
RIGHT_LOWER_Y = -52.3875
RIGHT_UPPER_X = 59.48
RIGHT_UPPER_Y = 21.7
TOP_ARC_MID_Y = 92.075
DEPTH = 25.4
lower_mid_y = -TOP_ARC_MID_Y
top_cy = (TOP_ARC_MID_Y**2 - RIGHT_UPPER_X**2 - RIGHT_UPPER_Y**2) / (2 * (TOP_ARC_MID_Y - RIGHT_UPPER_Y))
top_r = math.hypot(RIGHT_UPPER_X, RIGHT_UPPER_Y - top_cy)
top_start = math.degrees(math.atan2(RIGHT_UPPER_Y - top_cy, RIGHT_UPPER_X))
bottom_cy = (lower_mid_y**2 - RIGHT_LOWER_X**2 - RIGHT_LOWER_Y**2) / (2 * (lower_mid_y - RIGHT_LOWER_Y))
bottom_r = math.hypot(RIGHT_LOWER_X, RIGHT_LOWER_Y - bottom_cy)
bottom_start = math.degrees(math.atan2(RIGHT_LOWER_Y - bottom_cy, -RIGHT_LOWER_X)) % 360
bottom_end = math.degrees(math.atan2(RIGHT_LOWER_Y - bottom_cy, RIGHT_LOWER_X)) % 360
if bottom_end <= bottom_start:
    bottom_end += 360
profile = s3d.poly([
    (RIGHT_LOWER_X, RIGHT_LOWER_Y),
    (RIGHT_UPPER_X, RIGHT_UPPER_Y),
    s3d.arc(center=(0, top_cy), r=top_r, start=top_start, end=180-top_start),
    (-RIGHT_UPPER_X, RIGHT_UPPER_Y),
    (-RIGHT_LOWER_X, RIGHT_LOWER_Y),
    s3d.arc(center=(0, bottom_cy), r=bottom_r, start=bottom_start, end=bottom_end),
])
s3d.extrude("ProfileExtrusion", profile, DEPTH)