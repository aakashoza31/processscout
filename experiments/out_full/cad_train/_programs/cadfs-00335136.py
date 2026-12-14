import sand3d as s3d

HALF_LENGTH = 25
AXIS_Y = -10.87
LEFT_PROFILE_Y = 24.13
RIGHT_PROFILE_Y = -2.4
LENGTH = 2 * HALF_LENGTH
LEFT_RADIUS = LEFT_PROFILE_Y - AXIS_Y
RIGHT_RADIUS = RIGHT_PROFILE_Y - AXIS_Y

frustum = s3d.cone("frustum", LEFT_RADIUS * 2, LENGTH, d2=RIGHT_RADIUS * 2)
frustum = s3d.at(frustum, rx=90, ry=0, rz=90)
frustum = s3d.at(frustum, z=LEFT_RADIUS)
