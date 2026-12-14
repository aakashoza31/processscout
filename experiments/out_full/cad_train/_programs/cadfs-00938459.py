import sand3d as s3d

RADIUS = 12.7
DEPTH = 25.4

# Rounded coordinates of the source's seven-sided XY sketch.
FIRST_PROFILE_POINTS = [(-4.21, 13.45), (7.89, 11.68), (14.05, 1.12), (9.63, -10.29), (-2.04, -13.95), (-12.18, -7.10), (-13.14, 5.09)]
CORNER = 5.26

first = s3d.at(s3d.extrude("FirstProfilePrism", s3d.poly(FIRST_PROFILE_POINTS), DEPTH, both=True), z=DEPTH / 2)
second_profile = s3d.poly([(-CORNER, RADIUS), (CORNER, RADIUS), (RADIUS, CORNER), (RADIUS, -CORNER), (CORNER, -RADIUS), (-CORNER, -RADIUS), (-RADIUS, -CORNER), (-RADIUS, CORNER)])
second = s3d.extrude("SecondProfilePrism", second_profile, DEPTH, both=True, on=s3d.Frame((0, 0, DEPTH / 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.intersect(first, second)