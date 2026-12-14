import sand3d as s3d
import math

RIGHT_RADIUS = 45.92
LEFT_RADIUS = 27.5
LEFT_CENTER_X = -98.63
DEPTH = 20

X_SHIFT = -(RIGHT_RADIUS + LEFT_CENTER_X - LEFT_RADIUS) / 2
# Measured upper and lower left-circle transition points from the source, in mm.
UPPER_X = -103.56
UPPER_Y = 27.05
LOWER_X = -100.62
LOWER_Y = -27.43
LEFT_UPPER = (UPPER_X + X_SHIFT, UPPER_Y)
LEFT_LOWER = (LOWER_X + X_SHIFT, LOWER_Y)
LEFT_CENTER = LEFT_CENTER_X + X_SHIFT
LEFT_UPPER_ANGLE = math.degrees(math.atan2(UPPER_Y, UPPER_X - LEFT_CENTER_X))
LEFT_LOWER_ANGLE = math.degrees(math.atan2(LOWER_Y, LOWER_X - LEFT_CENTER_X))
if LEFT_LOWER_ANGLE < LEFT_UPPER_ANGLE:
    LEFT_LOWER_ANGLE += 360

outline = s3d.poly([
    s3d.arc(center=(X_SHIFT, 0), r=RIGHT_RADIUS, start=-90, end=90),
    LEFT_UPPER,
    s3d.arc(center=(LEFT_CENTER, 0), r=LEFT_RADIUS, start=LEFT_UPPER_ANGLE, end=LEFT_LOWER_ANGLE),
])
part = s3d.extrude("ExtrudedProfile", outline, DEPTH)