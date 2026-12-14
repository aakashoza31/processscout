import sand3d as s3d
import math

HALF_SIDE = 7.5
NECK_HALF_WIDTH = 2
SHOULDER_X = 4
SHOULDER_Y = -10
ARC_MID_Y = -12
ARC_CENTER_Y = -6
THICKNESS = 4
OFFSET = 25

PROFILE = s3d.poly([
    (-HALF_SIDE, HALF_SIDE),
    (HALF_SIDE, HALF_SIDE),
    (HALF_SIDE, -HALF_SIDE),
    (NECK_HALF_WIDTH, -HALF_SIDE),
    (SHOULDER_X, SHOULDER_Y),
    s3d.arc(center=(0, ARC_CENTER_Y), r=ARC_CENTER_Y - ARC_MID_Y,
            start=math.degrees(math.atan2(SHOULDER_Y - ARC_CENTER_Y, SHOULDER_X)),
            end=math.degrees(math.atan2(SHOULDER_Y - ARC_CENTER_Y, -SHOULDER_X))),
    (-NECK_HALF_WIDTH, -HALF_SIDE),
    (-HALF_SIDE, -HALF_SIDE),
])
PART = s3d.extrude("ExtrudedSketch", PROFILE, THICKNESS)