import sand3d as s3d

HEIGHT = 25.4

# XY coordinates of the original sketch outline, rounded to 0.01 mm.
PROFILE_POINTS = [(0, 114.38), (-129.80, 0), (-14.29, -131.07), (115.51, -16.68)]

part = s3d.extrude("ExtrudedProfile", s3d.poly(PROFILE_POINTS), HEIGHT)
part = s3d.at(part, x=7.145, y=8.345)