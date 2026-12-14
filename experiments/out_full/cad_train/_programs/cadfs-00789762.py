import sand3d as s3d

PROFILE_DIAMETER = 2.0
PROFILE_OFFSET = -11.2

# Control points are translated to the origin and their XY spans fitted to the target box.
PATH_POINTS = [(18.67, -70.88, 4.13), (3.20, 10.43, 4.13), (18.67, 70.37, 4.13)]
START_TANGENT = (-45.59, 158.03, 0.0)
END_TANGENT = (47.89, 123.79, 0.0)

path = s3d.spline(PATH_POINTS, tangents=(START_TANGENT, END_TANGENT))
profile = s3d.at(s3d.circle(PROFILE_DIAMETER), x=PROFILE_OFFSET)
s3d.sweep("SweptSpline", profile, path)