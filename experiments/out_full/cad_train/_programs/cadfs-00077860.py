import sand3d as s3d

HALF_WIDTH = 10.8458
TOP_Y = 14.2875
SIDE_X = 7.9375
BOTTOM_Y = -1.9304
ARC_MID_Y = 9.3
CUTOUT_RADIUS = 5.715
DEPTH = 50.8
PROFILE_Y_SHIFT = -(TOP_Y + BOTTOM_Y) / 2
profile = s3d.poly([
    (-HALF_WIDTH, TOP_Y + PROFILE_Y_SHIFT),
    s3d.arc(through=(0, ARC_MID_Y + PROFILE_Y_SHIFT), to=(HALF_WIDTH, TOP_Y + PROFILE_Y_SHIFT)),
    (SIDE_X, BOTTOM_Y + PROFILE_Y_SHIFT),
    (-SIDE_X, BOTTOM_Y + PROFILE_Y_SHIFT),
])
body = s3d.extrude("ExtrudedProfile", profile, DEPTH)
s3d.hole(body, CUTOUT_RADIUS * 2, on=(0, PROFILE_Y_SHIFT))