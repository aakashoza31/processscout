import sand3d as s3d
import math

LEFT_RADIUS = 15
RIGHT_RADIUS = 10
RIGHT_CENTER_X = 30
EXTRUDE_DEPTH = 50.8
PROFILE_X_CENTER = (RIGHT_CENTER_X + RIGHT_RADIUS - LEFT_RADIUS) / 2

# Tangency endpoints from the source sketch, shifted by the profile bounding-box centre.
LOWER_TANGENT = (28.8 - PROFILE_X_CENTER, -9.93)
UPPER_TANGENT = (31.6 - PROFILE_X_CENTER, 9.87)
RIGHT_ARC_CENTER_X = RIGHT_CENTER_X - PROFILE_X_CENTER
RIGHT_ARC_START = math.degrees(math.atan2(LOWER_TANGENT[1], LOWER_TANGENT[0] - RIGHT_ARC_CENTER_X))
RIGHT_ARC_END = math.degrees(math.atan2(7.79, 36.27 - PROFILE_X_CENTER - RIGHT_ARC_CENTER_X))

profile = s3d.poly([
    s3d.arc(center=(-PROFILE_X_CENTER, 0), r=LEFT_RADIUS, start=90, end=270),
    LOWER_TANGENT,
    s3d.arc(center=(RIGHT_ARC_CENTER_X, 0), r=RIGHT_RADIUS, start=RIGHT_ARC_START, end=RIGHT_ARC_END),
    UPPER_TANGENT,
])
shape = s3d.extrude("ExtrudedSketch", profile, EXTRUDE_DEPTH)